import abc
import json
from typing import Dict, Any, List, Type, Tuple

from qgis.PyQt.QtCore import QRectF, QMarginsF
from qgis.PyQt.QtGui import QPainter, QPainterPath, QPen, QBrush, QColor
from qgis.core import QgsRenderContext, QgsUnitTypes, QgsTextFormat, QgsTextRenderer, Qgis

from SAGisXPlanung.BPlan.BP_Bebauung.enums import BP_BebauungsArt, BP_Bauweise, BP_Dachform
from SAGisXPlanung.XPlan.enums import XP_AllgArtDerBaulNutzung, XP_BesondereArtDerBaulNutzung, XP_ArtHoehenbezug
from SAGisXPlanung.ext.roman import to_roman


def stroke_circle(rect: QRectF, context: QgsRenderContext):
    painter: QPainter = context.painter()
    painter.save()

    inset = context.convertToPainterUnits(0.5, QgsUnitTypes.RenderUnit.RenderMapUnits)
    pen_width = context.convertToPainterUnits(0.25, QgsUnitTypes.RenderUnit.RenderMapUnits)
    radius = (rect.height() / 2) - inset
    path = QPainterPath()
    path.addEllipse(rect.center(), radius, radius)
    pen: QPen = painter.pen()
    pen.setWidthF(pen_width)
    painter.strokePath(path, pen)

    painter.restore()


def stroke_triangle(rect: QRectF, context: QgsRenderContext):
    painter: QPainter = context.painter()
    painter.save()

    pen_width = context.convertToPainterUnits(0.25, QgsUnitTypes.RenderUnit.RenderMapUnits)

    path = QPainterPath()
    path.moveTo(rect.left() + (rect.width() / 2), rect.top())
    path.lineTo(rect.bottomLeft())
    path.lineTo(rect.bottomRight())
    path.lineTo(rect.left() + (rect.width() / 2), rect.top())

    pen: QPen = painter.pen()
    pen.setWidthF(pen_width)
    painter.strokePath(path, pen)
    painter.fillPath(path, QBrush(QColor("white")))

    painter.restore()


class InvalidCellContent(ValueError):
    """The layer field `cell_content` cannot be read"""


class TableCell(abc.ABC):
    """ Cell of a Nutzungsschablone.

    A cell is created from the attribute values of a BP_BaugebietsTeilFlaeche (`from_attributes`). The layer field
    `cell_content` only holds what is painted: the text lines of each cell and its boolean `flags`. The field may come
    from a project file of unknown origin, so it is read as plain JSON and checked strictly (`from_dict`); never decode
    it into anything else than strings and booleans.
    """

    # mysterious scaling parameter for drawing inside rect using QgsTextRenderer
    # no clue why that is even needed and why 0.1 works as a value
    FONT_SCALE = 0.1

    # names of the boolean painting options of a cell, stored next to its text lines
    flags: Tuple[str, ...] = ()

    _cell_registry: Dict[str, Type['TableCell']] = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        # Register each subclass by its class name
        TableCell._cell_registry[cls.__name__] = cls

    def __init__(self, lines: List[str] = None, **flags: bool):
        self.lines = lines or []
        for flag in self.flags:
            setattr(self, flag, flags.get(flag, False))

        self.text_format = QgsTextFormat()
        self.text_format.setSizeUnit(QgsUnitTypes.RenderUnit.RenderMillimeters)

    @classmethod
    @abc.abstractmethod
    def from_attributes(cls, attributes: dict) -> 'TableCell':
        """Create the cell from the attribute values of a BP_BaugebietsTeilFlaeche"""

    @abc.abstractmethod
    def paint(self, rect: QRectF, context: QgsRenderContext):
        pass

    @property
    @abc.abstractmethod
    def name(self):
        pass

    def to_dict(self) -> Dict[str, Any]:
        """Convert cell to dictionary for JSON serialization"""
        return {
            'class_name': self.__class__.__name__,
            'lines': self.lines,
            **{flag: getattr(self, flag) for flag in self.flags}
        }

    @classmethod
    def from_dict(cls, data: Any) -> 'TableCell':
        """Create cell instance from dictionary, raises InvalidCellContent if the data is not a valid cell"""
        if not isinstance(data, dict):
            raise InvalidCellContent(f"Cell is not an object: {data!r}")

        cell_class = cls._cell_registry.get(data.get('class_name'))
        if cell_class is None:
            raise InvalidCellContent(f"Unknown cell class: {data.get('class_name')!r}")

        lines = data.get('lines', [])
        if not isinstance(lines, list) or not all(isinstance(line, str) for line in lines):
            raise InvalidCellContent(f"Lines of a cell must be a list of strings: {lines!r}")

        flags = {flag: data.get(flag, False) for flag in cell_class.flags}
        if not all(isinstance(value, bool) for value in flags.values()):
            raise InvalidCellContent(f"Flags of a cell must be booleans: {flags!r}")

        return cell_class(lines, **flags)

    @staticmethod
    def serialize_cells(cells: List['TableCell']) -> str:
        """Serialize a list of TableCell objects to JSON string"""
        return json.dumps([cell.to_dict() for cell in cells])

    @staticmethod
    def deserialize_cells(json_string: str) -> List['TableCell']:
        """Deserialize JSON string to list of TableCell objects, raises InvalidCellContent if it cannot be read"""
        try:
            cells = json.loads(json_string)
        except json.JSONDecodeError as e:
            raise InvalidCellContent(f"Cell content is not valid JSON: {e}") from e

        if not isinstance(cells, list):
            raise InvalidCellContent("Cell content is not a list of cells")

        return [TableCell.from_dict(cell_dict) for cell_dict in cells]


class ArtDerBaulNutzungCell(TableCell):
    name = 'Art d. baulichen Nutzung'
    affected_columns = ['allgArtDerBaulNutzung', 'besondereArtDerBaulNutzung', 'MaxZahlWohnungen']

    nutzungsArten = {
        XP_AllgArtDerBaulNutzung.WohnBauflaeche: 'W',
        XP_AllgArtDerBaulNutzung.GemischteBauflaeche: 'M',
        XP_AllgArtDerBaulNutzung.GewerblicheBauflaeche: 'G',
        XP_AllgArtDerBaulNutzung.SonderBauflaeche: 'S',
    }

    spezNutzungsArten = {
        XP_BesondereArtDerBaulNutzung.Kleinsiedlungsgebiet: 'S',
        XP_BesondereArtDerBaulNutzung.ReinesWohngebiet: 'R',
        XP_BesondereArtDerBaulNutzung.AllgWohngebiet: 'A',
        XP_BesondereArtDerBaulNutzung.BesonderesWohngebiet: 'B',
        XP_BesondereArtDerBaulNutzung.Dorfgebiet: 'D',
        XP_BesondereArtDerBaulNutzung.Mischgebiet: 'I',
        XP_BesondereArtDerBaulNutzung.UrbanesGebiet: 'U',
        XP_BesondereArtDerBaulNutzung.Kerngebiet: 'K',
        XP_BesondereArtDerBaulNutzung.Gewerbegebiet: 'E',
        XP_BesondereArtDerBaulNutzung.Industriegebiet: 'I',
        XP_BesondereArtDerBaulNutzung.Wochenendhausgebiet: 'O\r WOCH',
        XP_BesondereArtDerBaulNutzung.Sondergebiet: 'O',
        XP_BesondereArtDerBaulNutzung.SondergebietSonst: 'O',
        XP_BesondereArtDerBaulNutzung.SondergebietErholung: '0',
        XP_BesondereArtDerBaulNutzung.SonstigesGebiet: ''
    }

    @classmethod
    def from_attributes(cls, attributes: dict) -> 'ArtDerBaulNutzungCell':
        text = ''
        if attributes.get('allgArtDerBaulNutzung') is not None:
            text += cls.nutzungsArten[attributes['allgArtDerBaulNutzung']]
        if isinstance(attributes.get('besondereArtDerBaulNutzung'), XP_BesondereArtDerBaulNutzung):
            text += cls.spezNutzungsArten[attributes['besondereArtDerBaulNutzung']]

        lines = [text]
        if a := attributes.get('MaxZahlWohnungen', ''):
            lines.append(f'{a} Wo')
        return cls(lines)

    def paint(self, rect: QRectF, context: QgsRenderContext):
        text_format = QgsTextFormat()
        text_format.setSizeUnit(QgsUnitTypes.RenderUnit.RenderMillimeters)
        text_format.setSize(rect.height() * self.FONT_SCALE)
        QgsTextRenderer().drawText(rect, 0, QgsTextRenderer.HAlignment.AlignCenter, self.lines,
                                   context, text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                   Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                   Qgis.TextLayoutMode.Rectangle)


class ZahlVollgeschosseCell(TableCell):
    name = 'Anzahl der Vollgeschosse'
    affected_columns = ['Z', 'Zzwingend', 'Zmin', 'Zmax', 'Z_Ausn', 'Z_Staffel', 'Z_Dach']
    flags = ('circle',)

    @classmethod
    def from_attributes(cls, attributes: dict) -> 'ZahlVollgeschosseCell':
        text = ""
        zwingend = False
        staffel = False
        if (Zmin := attributes.get('Zmin')) and (Zmax := attributes.get('Zmax')):
            text = f"{to_roman(Zmin)}-{to_roman(Zmax)}"
        elif Zzwingend := attributes.get('Zzwingend'):
            text = f"{to_roman(Zzwingend)}"
            zwingend = True
        elif Z := attributes.get('Z'):
            text = f"{to_roman(Z)}"

        if Z_Staffel := attributes.get('Z_Staffel'):
            staffel = True
            text += f" + {Z_Staffel} St."

        return cls([text], circle=zwingend and not staffel)

    def paint(self, rect: QRectF, context: QgsRenderContext):
        self.text_format.setSize(rect.height() * self.FONT_SCALE)
        QgsTextRenderer().drawText(rect, 0, QgsTextRenderer.HAlignment.AlignCenter, self.lines, context,
                                   self.text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                   Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                   Qgis.TextLayoutMode.Rectangle)

        if self.circle:
            stroke_circle(rect, context)


class BaumasseCell(TableCell):
    name = 'Baumasse / Baumassenzahl'
    affected_columns = ['BM', 'BMZ', 'BM_Ausn', 'BMZ_Ausn']

    @classmethod
    def from_attributes(cls, attributes: dict) -> 'BaumasseCell':
        BMZ = attributes.get('BMZ')
        BM = attributes.get('BM')
        lines = [
            f'BM {BM:.0f} m\N{SUPERSCRIPT THREE}' if BM else None,
            f'BMZ {BMZ:.2f}' if BMZ else None,
        ]
        return cls(list(filter(None, lines)))

    def paint(self, rect: QRectF, context: QgsRenderContext):
        if not self.lines:
            return

        self.text_format.setSize(rect.height() * (self.FONT_SCALE / len(self.lines)))
        QgsTextRenderer().drawText(rect, 0, QgsTextRenderer.HAlignment.AlignCenter, self.lines, context,
                                   self.text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                   Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                   Qgis.TextLayoutMode.Rectangle)


class GrundGeschossflaecheCell(TableCell):
    name = 'Grundfläche / Geschossfläche'
    affected_columns = ['GF', 'GFmin', 'GFmax', 'GR', 'GR_Ausn']

    @classmethod
    def from_attributes(cls, attributes: dict) -> 'GrundGeschossflaecheCell':
        GR = attributes.get('GR')
        GF = attributes.get('GF')
        GFmin = attributes.get('GFmin')
        GFmax = attributes.get('GFmax')
        gf_text = (
            f'GF {cls._num_format(GFmin)}-{cls._num_format(GFmax)} m\N{SUPERSCRIPT TWO}'
            if GFmin is not None and GFmax is not None
            else f'GF {cls._num_format(GF)} m\N{SUPERSCRIPT TWO}' if GF else None
        )
        lines = [
            f'GR {cls._num_format(GR)} m\N{SUPERSCRIPT TWO}' if GR else None,
            gf_text
        ]
        return cls(list(filter(None, lines)))

    @staticmethod
    def _num_format(val):
        return f'{val:.2f}' if val % 1 else f'{int(val)}'

    def paint(self, rect: QRectF, context: QgsRenderContext):
        if not self.lines:
            return

        self.text_format.setSize(rect.height() * (self.FONT_SCALE / len(self.lines)))
        QgsTextRenderer().drawText(rect, 0, QgsTextRenderer.HAlignment.AlignCenter, self.lines, context,
                                   self.text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                   Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                   Qgis.TextLayoutMode.Rectangle)


class GrundflaechenzahlCell(TableCell):
    name = 'Grundflächenzahl'
    affected_columns = ['GRZ', 'GRZmin', 'GRZmax', 'GRZ_Ausn']

    @classmethod
    def from_attributes(cls, attributes: dict) -> 'GrundflaechenzahlCell':
        text = ""
        if (GRZmin := attributes.get('GRZmin')) and (GRZmax := attributes.get('GRZmax')):
            text = f"{GRZmin} - {GRZmax}"
        elif GRZ := attributes.get('GRZ'):
            text = f"{GRZ}"
        return cls([text])

    def paint(self, rect: QRectF, context: QgsRenderContext):
        self.text_format.setSize(rect.height() * self.FONT_SCALE)
        QgsTextRenderer().drawText(rect, 0, QgsTextRenderer.HAlignment.AlignCenter, self.lines, context,
                                   self.text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                   Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                   Qgis.TextLayoutMode.Rectangle)


class GeschossflaechenzahlCell(TableCell):
    name = 'Geschossflächenzahl'
    affected_columns = ['GFZ', 'GFZmin', 'GFZmax', 'GFZ_Ausn']

    @classmethod
    def from_attributes(cls, attributes: dict) -> 'GeschossflaechenzahlCell':
        # two lines (minimum, maximum) are painted as a range
        if (GFZmin := attributes.get('GFZmin')) and (GFZmax := attributes.get('GFZmax')):
            return cls([f"{GFZmin}", f"{GFZmax}"])
        elif GFZ := attributes.get('GFZ'):
            return cls([f"{GFZ}"])
        return cls()

    def paint(self, rect: QRectF, context: QgsRenderContext):
        if not self.lines:
            return

        self.text_format.setSize(rect.height() * self.FONT_SCALE)

        if len(self.lines) == 1:
            QgsTextRenderer().drawText(rect, 0, QgsTextRenderer.HAlignment.AlignCenter, self.lines, context,
                                       self.text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                       Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                       Qgis.TextLayoutMode.Rectangle)

            stroke_circle(rect, context)
        else:
            rect_left = QRectF(rect.left(), rect.top(), rect.height(), rect.height())
            stroke_circle(rect_left, context)
            QgsTextRenderer().drawText(rect_left, 0, QgsTextRenderer.HAlignment.AlignCenter, [self.lines[0]], context,
                                       self.text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                       Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                       Qgis.TextLayoutMode.Rectangle)

            rect_right = QRectF(rect.right()-rect.height(), rect.top(), rect.height(), rect.height())
            stroke_circle(rect_right, context)
            QgsTextRenderer().drawText(rect_right, 0, QgsTextRenderer.HAlignment.AlignCenter, [self.lines[1]], context,
                                       self.text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                       Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                       Qgis.TextLayoutMode.Rectangle)


class BebauungsArtCell(TableCell):
    name = 'Art der Bebauung'
    affected_columns = ['bebauungsArt']

    bebauungsart = {
        BP_BebauungsArt.Einzelhaeuser: 'E',
        BP_BebauungsArt.EinzelDoppelhaeuser: 'ED',
        BP_BebauungsArt.EinzelhaeuserHausgruppen: 'EG',
        BP_BebauungsArt.Doppelhaeuser: 'D',
        BP_BebauungsArt.DoppelhaeuserHausgruppen: 'DG',
        BP_BebauungsArt.Hausgruppen: 'G',
        BP_BebauungsArt.Reihenhaeuser: 'R',
        BP_BebauungsArt.EinzelhaeuserDoppelhaeuserHausgruppen: 'EDG'
    }

    @classmethod
    def from_attributes(cls, attributes: dict) -> 'BebauungsArtCell':
        if a := attributes.get('bebauungsArt'):
            return cls([cls.bebauungsart[a]])
        return cls()

    def paint(self, rect: QRectF, context: QgsRenderContext):
        if not self.lines:
            return

        self.text_format.setSize(rect.height() * self.FONT_SCALE)

        inset = context.convertToPainterUnits(0.5, QgsUnitTypes.RenderUnit.RenderMapUnits)
        width_offset = rect.width() / 6
        triangle_rect = rect.marginsRemoved(QMarginsF(inset + width_offset, inset, inset + width_offset, inset))
        stroke_triangle(triangle_rect, context)

        QgsTextRenderer().drawText(triangle_rect, 0, QgsTextRenderer.HAlignment.AlignCenter, ['', *self.lines], context,
                                   self.text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                   Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                   Qgis.TextLayoutMode.Rectangle)


class BauweiseCell(TableCell):
    name = 'Bauweise'
    affected_columns = ['bauweise']

    bauweise = {
        BP_Bauweise.OffeneBauweise: 'o',
        BP_Bauweise.GeschlosseneBauweise: 'g',
        BP_Bauweise.AbweichendeBauweise: 'a',
        BP_Bauweise.KeineAngabe: '',
    }

    @classmethod
    def from_attributes(cls, attributes: dict) -> 'BauweiseCell':
        if (a := attributes.get('bauweise')) and (text := cls.bauweise[a]):
            return cls([text])
        return cls()

    def paint(self, rect: QRectF, context: QgsRenderContext):
        if not self.lines:
            return

        self.text_format.setSize(rect.height() * self.FONT_SCALE)

        QgsTextRenderer().drawText(rect, 0, QgsTextRenderer.HAlignment.AlignCenter, self.lines, context,
                                   self.text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                   Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                   Qgis.TextLayoutMode.Rectangle)


class DachformCell(TableCell):
    name = 'Dachform'
    affected_columns = ['dachgestaltung.dachform']

    dachform = {
        BP_Dachform.Flachdach: 'FD',
        BP_Dachform.Pultdach: 'PD',
        BP_Dachform.VersetztesPultdach: 'VPD',
        BP_Dachform.GeneigtesDach: 'GD',
        BP_Dachform.Satteldach: 'SD',
        BP_Dachform.Walmdach: 'WD',
        BP_Dachform.KrueppelWalmdach: 'KWD',
        BP_Dachform.Mansarddach: 'MD',
        BP_Dachform.Zeltdach: 'ZD',
        BP_Dachform.Kegeldach: 'KeD',
        BP_Dachform.Kuppeldach: 'KuD',
        BP_Dachform.Sheddach: 'ShD',
        BP_Dachform.Bogendach: 'BD',
        BP_Dachform.Turmdach: 'TuD',
        BP_Dachform.Tonnendach: 'ToD',
        BP_Dachform.Mischform: 'GDF',
        BP_Dachform.Sonstiges: 'SDF',
    }

    @classmethod
    def from_attributes(cls, attributes: dict) -> 'DachformCell':
        lines = []
        if dachform := attributes.get('dachform'):
            all_items = [cls.dachform[df] for df in dachform]
            midpoint = len(all_items) // 2
            lines = [' '.join(all_items[:midpoint]), ' '.join(all_items[midpoint:])]
        return cls(list(filter(None, lines)))

    def paint(self, rect: QRectF, context: QgsRenderContext):
        if not self.lines:
            return

        self.text_format.setSize(rect.height() * self.FONT_SCALE)

        QgsTextRenderer().drawText(rect, 0, QgsTextRenderer.HAlignment.AlignCenter, self.lines, context,
                                   self.text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                   Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                   Qgis.TextLayoutMode.Rectangle)


class DachneigungCell(TableCell):
    name = 'Dachneigung'
    affected_columns = ['dachgestaltung.DN', 'dachgestaltung.DNmin', 'dachgestaltung.DNmax', 'dachgestaltung.DNZwingend']

    @classmethod
    def from_attributes(cls, attributes: dict) -> 'DachneigungCell':
        items_dict = {}
        if (DNmin := attributes.get('DNmin')) and (DNmax := attributes.get('DNmax')):
            for i, (low, high) in enumerate(zip(DNmin, DNmax)):
                if low and high:
                    items_dict[i] = f'{low}° - {high}°'
        if DN := attributes.get('DN'):
            for i, dn in enumerate(DN):
                if dn:
                    items_dict[i] = f'{dn}°'

        item_list = [items_dict[key] for key in sorted(items_dict.keys())]
        midpoint = len(item_list) // 2
        lines = [' '.join(item_list[:midpoint]), ' '.join(item_list[midpoint:])]
        return cls(list(filter(None, lines)))

    def paint(self, rect: QRectF, context: QgsRenderContext):
        if not self.lines:
            return

        self.text_format.setSize(rect.height() * self.FONT_SCALE)

        QgsTextRenderer().drawText(rect, 0, QgsTextRenderer.HAlignment.AlignCenter, self.lines, context,
                                   self.text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                   Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                   Qgis.TextLayoutMode.Rectangle)


class BauHoeheCell(TableCell):
    name = 'Höhe baulicher Anlagen'
    affected_columns = [
        'hoehenangabe.hoehenbezug',
        'hoehenangabe.bezugspunkt',
        'hoehenangabe.hMin',
        'hoehenangabe.hMax',
        'hoehenangabe.hZwingend',
        'hoehenangabe.h'
    ]

    hoehenbezug_map = {
        XP_ArtHoehenbezug.absolutNHN: 'NHN',
        XP_ArtHoehenbezug.absolutNN: 'NN',
        XP_ArtHoehenbezug.absolutDHHN: 'DHHN',
        XP_ArtHoehenbezug.relativGelaendeoberkante: 'GOK',
        XP_ArtHoehenbezug.relativGehwegOberkante: 'Gehweg',
        XP_ArtHoehenbezug.relativBezugshoehe: '',
        XP_ArtHoehenbezug.relativStrasse: 'Straße',
        XP_ArtHoehenbezug.relativEFH: 'EFH'
    }

    @classmethod
    def from_attributes(cls, attributes: dict) -> 'BauHoeheCell':
        bezugspunkt = attributes.get('bezugspunkt')
        hoehenbezug = attributes.get('hoehenbezug')
        items_dict = {}
        if (hMin := attributes.get('hMin')) and (hMax := attributes.get('hMax')):
            for i, (bezug, low, high) in enumerate(zip(bezugspunkt, hMin, hMax)):
                if low and high:
                    items_dict[i] = f'{bezug.name or ""} {low}m - {high}m'
        if h := attributes.get('h'):
            for i, dn in enumerate(h):
                if dn:
                    items_dict[i] = f'{bezugspunkt[i].name or ""} {dn}m'

        for i in items_dict.keys():
            if display_hoehenbezug := cls.hoehenbezug_map[hoehenbezug[i]]:
                items_dict[i] += f' ü. {display_hoehenbezug}'

        lines = [items_dict[key] for key in sorted(items_dict.keys())]
        return cls(list(filter(None, lines)))

    def paint(self, rect: QRectF, context: QgsRenderContext):
        if not self.lines:
            return

        self.text_format.setSize(rect.height() * (self.FONT_SCALE / len(self.lines)))

        inset = context.convertToPainterUnits(0.5, QgsUnitTypes.RenderUnit.RenderMapUnits)
        rect = rect.marginsRemoved(QMarginsF(inset, inset, inset, inset))
        QgsTextRenderer().drawText(rect, 0, Qgis.TextHorizontalAlignment.Left, self.lines, context,
                                   self.text_format, True, QgsTextRenderer.VAlignment.AlignVCenter,
                                   Qgis.TextRendererFlags(Qgis.TextRendererFlag.WrapLines),
                                   Qgis.TextLayoutMode.Rectangle)
