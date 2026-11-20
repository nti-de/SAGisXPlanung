import asyncio
import functools
import html
import logging
import os
import traceback
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import quote

import qasync
from qgis.core import QgsDataSourceUri, QgsProviderRegistry
from qgis.utils import iface

from qgis.PyQt.QtCore import QSettings, Qt, QTimer
from qgis.PyQt.QtWidgets import QDialog, QLineEdit
from qgis.PyQt.QtGui import QIcon

from sqlalchemy import create_engine, text
from sqlalchemy.exc import DBAPIError
from sqlalchemy.ext.asyncio import create_async_engine

from SAGisXPlanung import BASE_DIR, VERSION, Session, SessionAsync
from SAGisXPlanung.config import QgsConfig
from SAGisXPlanung.core.connection import verify_db_connection, establish_session, IncompatibleDatabaseVersion
from SAGisXPlanung.core.upgrade_permissions import check_upgrade_permissions
from SAGisXPlanung.ext.spinner import loading_animation
from SAGisXPlanung.ext.toast import Toaster
from SAGisXPlanung.gui.style import load_svg, ApplicationColor, with_color_palette, apply_color
from SAGisXPlanung.gui.style.styles import TabBarStyle, ModernToolButtonStyle
from SAGisXPlanung.gui.widgets.commons import ValidationTrigger, ValidationManager, RegexValidator
from .basepage import SettingBinding, SettingsPage
from .database_upgrade_dialog import DatabaseUpgradeDialog

logger = logging.getLogger(__name__)


class UpgradeError(Exception):
    """The database upgrade could not run or did not reach the expected revision (message in German, HTML)."""


@dataclass
class RevisionMeta:
    current_revision: str = None
    expected_revision: str = None

    def is_valid(self) -> bool:
        return self.current_revision == self.expected_revision


style = '''
QTabWidget::pane {{
    border: none;
}}

QLabel[objectName="label_upgrade"] {{
    color: {_label_color_mute};
}}
'''


class DatabaseConfigPage(SettingsPage):
    def __init__(self, parent=None):
        super(DatabaseConfigPage, self).__init__(parent)
        self.ui = None
        self.database_revision = RevisionMeta()

        self.check_icon_base = QIcon(load_svg(os.path.join(BASE_DIR, 'gui/resources/check.svg'),
                                              color=ApplicationColor.Grey400))

        self.validation = ValidationManager()

    def setup_ui(self, ui):
        self.ui = ui
        self.setAutoFillBackground(True)

        self.ui.tab_database_actions.tabBar().setCursor(Qt.CursorShape.PointingHandCursor)
        self._tab_bar_style = TabBarStyle('Fusion')
        self._tab_bar_style.setParent(self)
        self._button_style = ModernToolButtonStyle('Fusion')
        self._button_style.setParent(self)
        self.ui.tab_database_actions.tabBar().setStyle(self._tab_bar_style)
        # Status icons are display-only: keep them out of tab focus.
        self.ui.connection_test_status_icon.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.ui.button_alert_icon.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.ui.tab_database_actions.setCurrentIndex(0)
        connection_icon = load_svg(os.path.join(BASE_DIR, 'gui/resources/chevrons-left-right-ellipsis.svg'),
                                   color=ApplicationColor.Secondary)
        creation_icon = load_svg(os.path.join(BASE_DIR, 'gui/resources/database-plus.svg'),
                                 color=ApplicationColor.Secondary)
        self.ui.tab_database_actions.tabBar().setTabIcon(0, connection_icon)
        self.ui.tab_database_actions.tabBar().setTabIcon(1, creation_icon)
        self.db_create_options = [w for w in self.ui.db_create_group.children() if isinstance(w, QLineEdit)]
        self.ui.db_create.setEnabled(False)
        self.ui.db_create.clicked.connect(self.on_database_create_clicked)
        for w in self.db_create_options:
            w.textChanged.connect(self.db_create_options_changed)

        db_name_validator = RegexValidator(r"^[A-Za-z_][A-Za-z0-9_]*$")
        numbers_only_validator = RegexValidator(r"^\d+$")
        self.validation.register(
            self.ui.db_name,
            validator=db_name_validator,
            error_message="Kein gültiger DB-Name (Nur alphanumerisch oder Unterstrich)",
            trigger=ValidationTrigger.FOCUS_OUT
        )
        self.validation.register(
            self.ui.db_port,
            validator=numbers_only_validator,
            error_message="Kein gültiger Port (Nur Ziffern erlaubt)",
            trigger=ValidationTrigger.FOCUS_OUT
        )

        self.ui.connection_test_status_icon.setIcon(self.check_icon_base)
        # schedule asyncio task and return None, so that void return type of sip method is satisfied
        # otherwise throws a lot of TypeError: invalid argument to sipBadCatcherResult()
        self.ui.connection_test_label.mousePressEvent = lambda e: asyncio.create_task(self.test_connection()) and None

        self.ui.button_alert_icon.setIcon(load_svg(os.path.join(BASE_DIR, 'gui/resources/warning.svg'),
                                                   color=ApplicationColor.MutedText))
        self.ui.button_upgrade.setIcon(load_svg(os.path.join(BASE_DIR, 'gui/resources/upgrade.svg'),
                                                color=ApplicationColor.Secondary))
        self.ui.button_upgrade.setCursor(Qt.CursorShape.PointingHandCursor)
        self.ui.button_upgrade.setStyle(self._button_style)

        self.ui.database_version_frame.hide()
        self.ui.button_upgrade.clicked.connect(self.on_revision_update_clicked)

        self.ui.label_extra_info.hide()
        self.ui.label_extra_info.setStyleSheet(f"color: {ApplicationColor.MutedText};")

        self.ui.tab_database_actions.setStyleSheet(style.format(
            _label_color_mute=ApplicationColor.MutedText
        ))
        with_color_palette(self.ui.tab_database_actions, [
            ApplicationColor.PrimaryText, ApplicationColor.Error, ApplicationColor.Success, ApplicationColor.MutedText
        ], class_='QLabel')
        self.register_settings()

    def setup_data(self):
        self.fill_connections()

    def register_settings(self):
        self.register_setting(
            SettingBinding(
                name='database_connection',
                get_value=self.connection_settings_value,
                save_value=self.save_connection_settings_value,
                normalize=lambda value: tuple(str(v) for v in value)
            ),
            self.ui.cbConnections.currentIndexChanged,
            self.ui.tbUsername.textChanged,
            self.ui.tbPassword.textChanged
        )

    @qasync.asyncSlot()
    async def on_database_create_clicked(self):
        if not self.validation.validate_all():
            return

        async with loading_animation(self.ui.tab_database) as spinner:
            database_created = False
            self.ui.db_create.setEnabled(False)
            db = self.ui.db_name.text()
            username = self.ui.db_username.text()
            password = quote(self.ui.db_password.text())
            host = self.ui.db_host.text()
            port = self.ui.db_port.text()

            self.ui.status_label.show()
            self.ui.status_label.setText('Datenbank erstellen...')
            self.ui.status_action.setText('')
            engine = create_async_engine(f"postgresql+asyncpg://{username}:{password}@{host}:{port}/postgres",
                                         isolation_level='AUTOCOMMIT')
            try:
                async with engine.connect() as conn:
                    await conn.execute(text(f'CREATE DATABASE {db}'))
                database_created = True

                self.ui.status_label.setText('XPlanung Schema erstellen...')

                # TODO: sqlalchemy+asyncpg can not execute multiple queries (sql file), as it is always using a prepared
                #  statement, even if not required at all
                # therefore creating schema currently needs to be run in an executor
                # https://github.com/MagicStack/asyncpg/issues/1041
                # https://github.com/sqlalchemy/sqlalchemy/issues/6467
                def create_schema():
                    engine = create_engine(f"postgresql://{username}:{password}@{host}:{port}/{db}")
                    with engine.begin() as conn:
                        with open(os.path.join(BASE_DIR, f'database/create_v{VERSION}.sql'),
                                  encoding='utf-8') as file:
                            conn.execute(text(file.read()))

                loop = asyncio.get_event_loop()
                await loop.run_in_executor(None, create_schema)

            except Exception as e:
                logger.exception(e)
                self.ui.status_label.setText(f"Fehler bei Schema-Erstellung: {e}")

                if database_created:
                    try:
                        await self.drop_database(username, password, host, port, db)
                    except Exception as rollback_error:
                        logger.exception(rollback_error)
                return
            finally:
                self.ui.db_create.setEnabled(True)
                spinner.stop()

            uri = QgsDataSourceUri()
            uri.setConnection(host, port, db, username, password)

            config = {
                "saveUsername": True,
                "savePassword": True,
                "estimatedMetadata": True,
                "metadataInDatabase": True,
            }

            metadata = QgsProviderRegistry.instance().providerMetadata('postgres')
            connection = metadata.createConnection(uri.uri(), config)
            connection.store(f"SAGis XPlanung: {db}")
            iface.browserModel().reload()

            self.ui.status_label.setText('Datenbank erstellt...')
            self.ui.status_action.setText('<a href="..link">Neue Konfiguration anwenden</a>')
            self.ui.status_action.mousePressEvent = functools.partial(self.status_action_apply_clicked, f"SAGis XPlanung: {db}")

    async def drop_database(self, username, password, host, port, db):
        engine = create_async_engine(
            f"postgresql+asyncpg://{username}:{password}@{host}:{port}/postgres",
            isolation_level='AUTOCOMMIT'
        )

        async with engine.begin() as conn:
            await conn.execute(text("""
                SELECT pg_terminate_backend(pid)
                FROM pg_stat_activity
                WHERE datname = :db
                AND pid <> pg_backend_pid()
            """), {"db": db})

            await conn.execute(text(f'DROP DATABASE IF EXISTS "{db}"'))

        await engine.dispose()

    def db_create_options_changed(self, t):
        self.ui.db_create.setEnabled(not any(e.text() == '' for e in self.db_create_options))

    def status_action_apply_clicked(self, new_connection_name: str, event):
        QgsConfig.set_value_if_changed(f"plugins/xplanung/connection", new_connection_name, normalize=str)
        self.fill_connections()

        self.ui.status_action.setText('')
        self.ui.status_label.setText(f'Neue Konfiguration {new_connection_name} ausgewählt.')
        QTimer.singleShot(5000, lambda: self.ui.status_label.setText(''))

        self.ui.status_action.mousePressEvent = lambda _: None
        self.ui.tab_database_actions.setCurrentIndex(0)

    def fill_connections(self):
        try:
            self.ui.cbConnections.currentIndexChanged.disconnect(self.on_connection_index_changed)
        except TypeError:
            pass

        self.ui.cbConnections.clear()

        qs = QSettings()
        qs.beginGroup("PostgreSQL/connections")
        conn_names = [cn for cn in qs.childGroups()]
        qs.endGroup()

        self.ui.cbConnections.addItems(conn_names)
        self.ui.cbConnections.currentIndexChanged.connect(self.on_connection_index_changed)

        index = 0
        for conn in conn_names:
            if conn == qs.value(f"plugins/xplanung/connection"):
                index = self.ui.cbConnections.findText(conn)
                break

        if index >= 0:
            self.ui.cbConnections.setCurrentIndex(index)
        elif conn_names:
            self.ui.cbConnections.setCurrentIndex(0)
        self.ui.cbConnections.currentIndexChanged.connect(self.on_connection_index_changed)
        self.on_connection_index_changed()

    def save_settings(self):
        changed = self.save_connection_settings_value(self.connection_settings_value())
        if changed:
            self.refresh_settings_snapshot()

    def connection_settings_value(self):
        conn_name = str(self.ui.cbConnections.currentText())
        return conn_name, self.ui.tbUsername.text(), self.ui.tbPassword.text()

    def save_connection_settings_value(self, value):
        conn_name, username, password = value
        changed = QgsConfig.set_value_if_changed(f"plugins/xplanung/connection", conn_name, normalize=str)
        changed = QgsConfig.set_value_if_changed(
            f"PostgreSQL/connections/{conn_name}/username",
            username,
            normalize=str
        ) or changed
        changed = QgsConfig.set_value_if_changed(
            f"PostgreSQL/connections/{conn_name}/password",
            password,
            normalize=str
        ) or changed

        if changed:
            establish_session(Session)
            establish_session(SessionAsync)
        return changed

    @qasync.asyncSlot()
    async def on_connection_index_changed(self):
        self.ui.connection_test_status_icon.setIcon(self.check_icon_base)
        self.ui.connection_test_result_label.setText(f'Verbindungstatus unbekannt')
        apply_color(self.ui.connection_test_result_label, ApplicationColor.MutedText)
        self.ui.database_version_frame.hide()

        conn_name = str(self.ui.cbConnections.currentText())
        qs = QSettings()
        username = qs.value(f"PostgreSQL/connections/{conn_name}/username", '')
        password = qs.value(f"PostgreSQL/connections/{conn_name}/password", '')
        service = qs.value(f"PostgreSQL/connections/{conn_name}/service", '')
        service_text = str(service).strip() if service else ""

        self.ui.tbUsername.setText(username)
        self.ui.tbPassword.setText(password)
        self.ui.label_extra_info.setVisible(bool(service_text))
        if service_text:
            t = f'PG Service Konfiguration <span style="color: {ApplicationColor.Primary};">{service}</span> angewendet...'
            self.ui.label_extra_info.setText(t)

        if not self._loading_settings:
            self.save_settings()

    @qasync.asyncSlot()
    async def on_revision_update_clicked(self):
        if self.database_revision.is_valid():
            return

        # apply credentials changed since the last connection test, so that the check and the upgrade use them
        self.save_settings()
        async with loading_animation(self.ui.tab_database):
            permissions = await asyncio.to_thread(check_upgrade_permissions, Session().get_bind())

        dialog = DatabaseUpgradeDialog(permissions, self.database_revision.current_revision,
                                       self.database_revision.expected_revision, parent=self)
        if not await self._confirm(dialog):
            return

        async with loading_animation(self.ui.tab_database):
            try:
                await asyncio.to_thread(self.upgrade_database_revision)
            except Exception as e:
                # no connection test afterwards: its message would replace the reason of the failure
                apply_color(self.ui.connection_test_result_label, ApplicationColor.Error)
                self.ui.connection_test_result_label.setText(self._upgrade_error_message(e))
                logger.error(e)
                logger.error(traceback.format_exc())
                return

            Toaster.showMessage(self, message='Datenbank erfolgreich aktualisiert!', corner=Qt.Corner.BottomRightCorner,
                                margin=20, icon=None, closable=False, color='#ffffff', background_color='#404040',
                                timeout=3000)
            self.ui.database_version_frame.hide()
            self.database_revision.current_revision = self.database_revision.expected_revision

            await self.test_connection()

    @staticmethod
    def _upgrade_error_message(error: Exception) -> str:
        if isinstance(error, UpgradeError):
            return str(error)
        # str() of a database error contains the whole SQL script; show the database's own message only
        reason = str(error.orig) if isinstance(error, DBAPIError) else str(error)
        # the <br> makes the label detect rich text, so that the escaped reason shows as plain text
        return f'Das Datenbank-Upgrade ist fehlgeschlagen:<br>{html.escape(reason.strip())}'

    @staticmethod
    async def _confirm(dialog: QDialog) -> bool:
        """Shows the dialog without exec(), which would nest a second event loop inside the running qasync task."""
        accepted = asyncio.get_running_loop().create_future()
        dialog.accepted.connect(lambda: accepted.done() or accepted.set_result(True))
        dialog.rejected.connect(lambda: accepted.done() or accepted.set_result(False))
        dialog.open()
        try:
            return await accepted
        finally:
            dialog.deleteLater()

    def upgrade_database_revision(self):
        rev = self.database_revision.current_revision
        target_rev = self.database_revision.expected_revision

        sql_dir = Path(BASE_DIR) / Path('database')
        migration_files = [f.stem for f in sql_dir.iterdir() if f.is_file() and '_' in f.stem]

        # find all scripts before running the first, so that a missing one does not leave the upgrade half done
        revision_sequence = self._find_revision_sequence(migration_files, rev, target_rev)

        engine = Session().get_bind()
        with engine.connect() as connection:
            for revision_file in revision_sequence:
                with open(os.path.join(sql_dir, f'{revision_file}.sql'), 'r', encoding='utf-8') as file:
                    sql_content = file.read()
                    connection.execute(text(sql_content))

            # each script commits itself; check that the database really reached the target revision
            new_rev = connection.execute(text('SELECT version_num FROM alembic_version')).scalar()
            connection.rollback()
        if new_rev != target_rev:
            raise UpgradeError(f'Das Datenbank-Upgrade ist fehlgeschlagen: Die Datenbank hat die Version '
                               f'<code>{new_rev}</code> statt <code>{target_rev}</code>.')

    @staticmethod
    def _find_revision_sequence(sequence, start, end):
        """The scripts (``<from>_<to>``) leading from revision start to end. Raises UpgradeError if one is missing."""
        result = []
        current = start

        # Create a dictionary to quickly look up the next revision in the sequence
        lookup = {item.split('_')[0]: item for item in sequence}

        # Continue adding items to the result until the end revision is reached
        while current != end:
            if current not in lookup or lookup[current] in result:
                raise UpgradeError(f'Für das Upgrade von Version <code>{start}</code> auf <code>{end}</code> fehlt '
                                   f'das Skript ab Version <code>{current}</code>. Die Datenbank wurde nicht '
                                   f'verändert. Bitte wenden Sie sich an den Support.')
            result.append(lookup[current])
            current = lookup[current].split('_')[1]

        return result

    async def test_connection(self):
        self.save_settings()

        def _test_connection():
            result, meta = verify_db_connection(raise_exeptions=True)

            self.ui.connection_test_result_label.setText(f'XPlan-Datenbank: {meta.revision}')
            apply_color(self.ui.connection_test_result_label, ApplicationColor.PrimaryText)

        spinner_args = {
            'radius': 4,
            'lines': 16,
            'line_length': 4,
        }
        async with loading_animation(self.ui.connection_test_status_icon, **spinner_args) as spinner:
            try:
                loop = asyncio.get_running_loop()
                await loop.run_in_executor(None, _test_connection)

                check_icon = QIcon(load_svg(os.path.join(BASE_DIR, 'gui/resources/check.svg'),
                                            color=ApplicationColor.Success))
                self.ui.connection_test_status_icon.setIcon(check_icon)
                apply_color(self.ui.connection_test_result_label, ApplicationColor.PrimaryText)

            except Exception as e:
                error_icon = QIcon(load_svg(os.path.join(BASE_DIR, 'gui/resources/error-outline.svg'),
                                            color=ApplicationColor.Error))
                self.ui.connection_test_status_icon.setIcon(error_icon)
                apply_color(self.ui.connection_test_result_label, ApplicationColor.Error)
                self.ui.connection_test_result_label.setText(str(e))
                logger.error(e)

                if isinstance(e, IncompatibleDatabaseVersion):
                    self.database_revision.current_revision = e.current_revision
                    self.database_revision.expected_revision = e.expected_revisions[0]
                    self.ui.database_version_frame.show()
