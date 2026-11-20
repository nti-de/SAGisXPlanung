from qgis.PyQt.QtGui import QPixmap, QPainter, QColor, QIcon, QImageReader
from qgis.PyQt.QtCore import QObject, QEvent, QSize

from .palette import ApplicationColor


def load_svg(svg, color=None):
    img = QPixmap(svg)
    if color is False:
        return QIcon(img)

    if color is None:
        color = ApplicationColor.PrimaryText

    _colorize(img, color)
    return QIcon(img)


def load_svg_sized(svg, size: int, color=None, device_pixel_ratio: float = 1.0) -> QIcon:
    """Like load_svg, but renders the SVG at the size it is shown at.

    load_svg rasterizes the SVG at its native size (mostly 24 px); shown larger or on a high-DPI screen, Qt scales
    that raster up and the icon looks blurred. ``size`` is in logical pixels, ``device_pixel_ratio`` is the one of the
    widget showing the icon (``widget.devicePixelRatioF()``).
    """
    pixel_size = round(size * device_pixel_ratio)
    reader = QImageReader(svg)
    reader.setScaledSize(QSize(pixel_size, pixel_size))
    img = QPixmap.fromImage(reader.read())
    _colorize(img, color if color is not None else ApplicationColor.PrimaryText)
    img.setDevicePixelRatio(device_pixel_ratio)
    return QIcon(img)


def _colorize(img: QPixmap, color) -> None:
    qp = QPainter(img)
    qp.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
    qp.fillRect(img.rect(), QColor(color))
    qp.end()


class SVGButtonEventFilter(QObject):
    """ Eventfilter to style common toolbutton widgets that use a svg icon"""

    def __init__(self, color='#6B7280', hover_color='#1F2937'):
        super().__init__()
        self.color = color
        self.hover_color = hover_color

    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.HoverEnter:
            obj.setIcon(load_svg(obj.icon().pixmap(obj.icon().actualSize(QSize(32, 32))), color=self.hover_color))
        elif event.type() == QEvent.Type.HoverLeave:
            obj.setIcon(load_svg(obj.icon().pixmap(obj.icon().actualSize(QSize(32, 32))), color=self.color))
        return False


