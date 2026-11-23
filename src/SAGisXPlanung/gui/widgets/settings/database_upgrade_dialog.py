import html
import os

from qgis.PyQt.QtCore import Qt, QSize
from qgis.PyQt.QtWidgets import QDialog, QFrame, QHBoxLayout, QLabel, QPushButton, QToolButton, QVBoxLayout

from SAGisXPlanung import BASE_DIR, DOCS_URL
from SAGisXPlanung.core.upgrade_permissions import UpgradePermissions
from SAGisXPlanung.gui.style import ApplicationColor
from SAGisXPlanung.gui.style.svg import load_svg_sized
from SAGisXPlanung.gui.style.styles import ModernToolButtonStyle, set_button_variant, ButtonVariant

UPGRADE_DOCS_URL = f'{DOCS_URL}/setup/update.html#benotigte-berechtigungen'

_style = """
QLabel#title {{
    font-weight: bold;
    font-size: 11pt;
}}
QLabel#muted {{
    color: {_muted};
}}
QFrame#status_box {{
    background-color: {_status_bg};
    border: 1px solid {_status_color};
    border-radius: 5px;
}}
QToolButton#icon {{
    background: transparent;
    border: none;
    padding: 0px;
}}
QFrame#status_box QLabel {{
    color: {_status_color};
    background: transparent;
    border: none;
}}
"""


class DatabaseUpgradeDialog(QDialog):
    """Asks for confirmation before the database upgrade and shows whether the database user may run it."""

    def __init__(self, permissions: UpgradePermissions, current_revision: str, target_revision: str,
                 parent=None):
        super().__init__(parent)
        self.setWindowTitle('Datenbank-Upgrade')
        self.setMinimumWidth(480)

        self._button_style = ModernToolButtonStyle('Fusion')
        self._button_style.setParent(self)

        status_color, status_bg = self._status_colors(permissions)
        self.setStyleSheet(_style.format(
            _muted=ApplicationColor.MutedText,
            _status_color=status_color,
            _status_bg=status_bg,
        ))

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 16)
        layout.setSpacing(12)

        layout.addLayout(self._create_header(current_revision, target_revision))
        layout.addWidget(self._create_status_box(permissions, status_color))
        layout.addStretch(1)
        layout.addLayout(self._create_buttons(permissions))

    @staticmethod
    def _status_colors(permissions: UpgradePermissions) -> tuple[str, str]:
        if not permissions.checked:
            return ApplicationColor.WarningText, ApplicationColor.WarningBackground
        if permissions.sufficient:
            return ApplicationColor.Success, ApplicationColor.SuccessBackground
        return ApplicationColor.Error, ApplicationColor.ErrorBackground

    def _icon_button(self, icon_name: str, color: str, size: int) -> QToolButton:
        """A display-only icon, rendered at its display size (load_svg's 24 px raster would be scaled up blurred)."""
        button = QToolButton(self)
        button.setObjectName('icon')
        button.setIcon(load_svg_sized(os.path.join(BASE_DIR, f'gui/resources/{icon_name}'), size, color=color,
                                      device_pixel_ratio=(self.parentWidget() or self).devicePixelRatioF()))
        button.setIconSize(QSize(size, size))
        button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        button.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        return button

    def _create_header(self, current_revision: str, target_revision: str) -> QHBoxLayout:
        header = QHBoxLayout()
        header.setSpacing(12)

        header.addWidget(self._icon_button('upgrade.svg', ApplicationColor.Primary, 32), 0,
                         Qt.AlignmentFlag.AlignTop)

        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)
        title = QLabel('Datenbank-Upgrade durchführen?')
        title.setObjectName('title')
        text_layout.addWidget(title)

        description = QLabel(
            'Das Upgrade ändert die Struktur der XPlan-Datenbank. Die Änderung gilt für alle Benutzer, die mit '
            'dieser Datenbank arbeiten.<br>'
            f'Version <code>{html.escape(current_revision or "?")}</code> &rarr; '
            f'<code>{html.escape(target_revision or "?")}</code>'
        )
        description.setObjectName('muted')
        description.setWordWrap(True)
        text_layout.addWidget(description)
        text_layout.addStretch(1)

        header.addLayout(text_layout, 1)
        return header

    def _create_status_box(self, permissions: UpgradePermissions, color: str) -> QFrame:
        box = QFrame()
        box.setObjectName('status_box')
        box_layout = QHBoxLayout(box)
        box_layout.setContentsMargins(12, 10, 12, 10)
        box_layout.setSpacing(10)

        if not permissions.checked:
            icon_name = 'warning.svg'
        elif permissions.sufficient:
            icon_name = 'check.svg'
        else:
            icon_name = 'error-outline.svg'
        box_layout.addWidget(self._icon_button(icon_name, color, 20), 0, Qt.AlignmentFlag.AlignTop)

        message = QLabel(self._status_message(permissions))
        message.setWordWrap(True)
        message.setTextFormat(Qt.TextFormat.RichText)
        box_layout.addWidget(message, 1)
        return box

    @staticmethod
    def _status_message(permissions: UpgradePermissions) -> str:
        if not permissions.checked:
            return ('Die Berechtigungen konnten nicht geprüft werden. Das Upgrade ist nur als Eigentümer der '
                    'Tabellen und Datenbankobjekte der XPlan-Datenbank möglich.')

        user = f'<b>{html.escape(permissions.user_name)}</b>'
        if permissions.sufficient:
            return f'Der Benutzer {user} hat die nötigen Rechte für das Upgrade.'

        reasons = []
        if permissions.missing_owners:
            owners = ', '.join(html.escape(owner) for owner in permissions.missing_owners)
            reasons.append(f'Eigentümer der Tabellen und Datenbankobjekte: {owners}')
        if not permissions.can_create:
            reasons.append('Keine Berechtigung zum Anlegen neuer Tabellen')
        details = ''.join(f'<br>&bull; {reason}' for reason in reasons)
        return (f'Dem Benutzer {user} fehlen die Rechte für das Upgrade.{details}<br>'
                'Bitte wenden Sie sich an Ihre Datenbank-Administration.')

    def _create_buttons(self, permissions: UpgradePermissions) -> QHBoxLayout:
        buttons = QHBoxLayout()
        buttons.setSpacing(8)

        docs_link = QLabel(f'<a href="{UPGRADE_DOCS_URL}">Mehr zum Datenbank-Upgrade</a>')
        docs_link.setOpenExternalLinks(True)
        docs_link.setToolTip(UPGRADE_DOCS_URL)
        buttons.addWidget(docs_link)
        buttons.addStretch(1)

        cancel_button = QPushButton('Abbrechen')
        cancel_button.clicked.connect(self.reject)
        buttons.addWidget(cancel_button)

        upgrade_button = QPushButton('Upgrade starten')
        upgrade_button.setEnabled(permissions.sufficient or not permissions.checked)
        upgrade_button.clicked.connect(self.accept)
        buttons.addWidget(upgrade_button)

        for button in (cancel_button, upgrade_button):
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setStyle(self._button_style)
            set_button_variant(button, ButtonVariant.SIMPLE)
            button.setAutoDefault(False)
        cancel_button.setDefault(True)
        cancel_button.setFocus()
        return buttons
