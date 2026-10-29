import json

import pytest

from qgis.PyQt.QtGui import QImage, QPainter
from qgis.core import QgsFeature, QgsField, QgsFields, QgsGeometry, QgsPointXY, QgsRenderContext
from qgis.PyQt.QtCore import QVariant

from SAGisXPlanung.BPlan.BP_Bebauung.enums import BP_Bauweise, BP_BebauungsArt, BP_Dachform
from SAGisXPlanung.XPlan.enums import XP_AllgArtDerBaulNutzung, XP_BesondereArtDerBaulNutzung
from SAGisXPlanung.core.buildingtemplate.template_cells import (TableCell, InvalidCellContent, ArtDerBaulNutzungCell,
                                                                ZahlVollgeschosseCell, GeschossflaechenzahlCell,
                                                                BauweiseCell, BebauungsArtCell, DachformCell)
from SAGisXPlanung.core.buildingtemplate.template_item import BuildingTemplateRenderer


def code_execution_payload(marker_file) -> dict:
    return {"__enum__": "builtins.exec", "value": f"open({str(marker_file)!r}, 'w').write('executed')"}


class TestTableCellSerialization:

    def test_roundtrip(self):
        cells = [
            ArtDerBaulNutzungCell.from_attributes({
                'allgArtDerBaulNutzung': XP_AllgArtDerBaulNutzung.WohnBauflaeche,
                'besondereArtDerBaulNutzung': XP_BesondereArtDerBaulNutzung.AllgWohngebiet,
                'MaxZahlWohnungen': 2
            }),
            ZahlVollgeschosseCell.from_attributes({'Zzwingend': 2}),
            GeschossflaechenzahlCell.from_attributes({'GFZmin': 0.4, 'GFZmax': 0.8}),
            BebauungsArtCell.from_attributes({'bebauungsArt': BP_BebauungsArt.Einzelhaeuser}),
            BauweiseCell.from_attributes({'bauweise': BP_Bauweise.OffeneBauweise}),
            DachformCell.from_attributes({'dachform': [BP_Dachform.Satteldach, BP_Dachform.Walmdach]}),
        ]

        restored = TableCell.deserialize_cells(TableCell.serialize_cells(cells))

        assert [type(cell) for cell in restored] == [type(cell) for cell in cells]
        assert [cell.lines for cell in restored] == [['WA', '2 Wo'], ['II'], ['0.4', '0.8'], ['E'], ['o'],
                                                     ['SD', 'WD']]
        assert restored[1].circle is True

    def test_serialized_content_is_plain_data(self):
        content = TableCell.serialize_cells([BauweiseCell.from_attributes({'bauweise': BP_Bauweise.OffeneBauweise})])

        assert json.loads(content) == [{'class_name': 'BauweiseCell', 'lines': ['o']}]

    def test_empty_cells(self):
        cells = [BauweiseCell.from_attributes({'bauweise': BP_Bauweise.KeineAngabe}),
                 GeschossflaechenzahlCell.from_attributes({})]

        assert [cell.lines for cell in TableCell.deserialize_cells(TableCell.serialize_cells(cells))] == [[], []]

    def test_audit_payload_is_not_executed(self, tmp_path):
        marker_file = tmp_path / 'executed.txt'
        old_format = [{'class_name': 'BauweiseCell', 'attributes': {'bauweise': code_execution_payload(marker_file)},
                       'text': ''}]

        # content of older plugin versions holds no lines: the cells stay empty until the layer is rebuilt
        restored = TableCell.deserialize_cells(json.dumps(old_format))

        assert [cell.lines for cell in restored] == [[]]
        assert not marker_file.exists()

    @pytest.mark.parametrize('cell', [
        {'class_name': 'BauweiseCell', 'lines': [{'__enum__': 'builtins.exec', 'value': 'x = 1'}]},
        {'class_name': 'BauweiseCell', 'lines': 'o'},
        {'class_name': 'ZahlVollgeschosseCell', 'lines': ['II'], 'circle': 'yes'},
        {'class_name': 'TableCell', 'lines': []},
        {'class_name': 'builtins.exec', 'lines': []},
        {'lines': ['o']},
        ['BauweiseCell'],
    ])
    def test_invalid_cell(self, cell):
        with pytest.raises(InvalidCellContent):
            TableCell.deserialize_cells(json.dumps([cell]))

    @pytest.mark.parametrize('content', ['', 'NULL', '[', '{"class_name": "BauweiseCell"}', '"o"'])
    def test_invalid_content(self, content):
        with pytest.raises(InvalidCellContent):
            TableCell.deserialize_cells(content)

    def test_unknown_keys_are_ignored(self):
        cell = {'class_name': 'BauweiseCell', 'lines': ['o'], 'attributes': {'bauweise': {'__enum__': 'os.system'}}}

        restored = TableCell.deserialize_cells(json.dumps([cell]))

        assert restored[0].lines == ['o']
        assert not hasattr(restored[0], 'attributes')


class TestBuildingTemplateRenderer:

    def test_render_invalid_content(self, tmp_path):
        marker_file = tmp_path / 'executed.txt'
        fields = QgsFields()
        for name, field_type in [('id', QVariant.String), ('skalierung', QVariant.Double),
                                 ('drehwinkel', QVariant.Double), ('zeilenAnz', QVariant.Int),
                                 ('cell_content', QVariant.String)]:
            fields.append(QgsField(name, field_type))
        feature = QgsFeature(fields)
        feature.setGeometry(QgsGeometry.fromPointXY(QgsPointXY(0, 0)))
        feature.setAttributes(['template', 1.0, 0.0, 3, json.dumps([{
            'class_name': 'BauweiseCell', 'lines': [code_execution_payload(marker_file)]
        }])])

        image = QImage(100, 100, QImage.Format.Format_ARGB32)
        painter = QPainter(image)
        try:
            context = QgsRenderContext.fromQPainter(painter)
            renderer = BuildingTemplateRenderer('sagisxplanung.buildingtemplate')

            with pytest.raises(InvalidCellContent):
                renderer.renderFeature(feature, context)
        finally:
            painter.end()
        assert not marker_file.exists()
