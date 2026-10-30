import logging
import os
from qgis.core import QgsMessageLog, Qgis


class QgisLogHandler(logging.Handler):
    LEVEL_MAP = {
        logging.DEBUG: Qgis.MessageLevel.Info,
        logging.INFO: Qgis.MessageLevel.Info,
        logging.WARNING: Qgis.MessageLevel.Warning,
        logging.ERROR: Qgis.MessageLevel.Critical,
        logging.CRITICAL: Qgis.MessageLevel.Critical,
    }

    def __init__(self, tag="SAGisXPlanung", level=logging.ERROR):
        super().__init__(level)
        self.tag = tag

    def emit(self, record):
        try:
            msg = self.format(record)
            qgis_level = self.LEVEL_MAP.get(record.levelno, Qgis.MessageLevel.Info)
            QgsMessageLog.logMessage(msg, self.tag, qgis_level)
        except Exception:
            self.handleError(record)


def _plugin_logger() -> logging.Logger:
    root_module_name = __name__.partition(".")[0]
    return logging.getLogger(root_module_name)


def setup_logger(base_dir):
    logger = _plugin_logger()
    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    if logger.handlers:
        return

    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    file_handler = logging.FileHandler(
        os.path.join(base_dir, "XPlanung.log"),
        encoding="utf-8",
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    qgis_handler = QgisLogHandler()
    qgis_handler.setLevel(logging.WARNING)
    qgis_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(qgis_handler)


def teardown_logger():
    """Removes and closes the handlers of the plugin logger.

    Must be called when the plugin is unloaded: an open log file inside the plugin folder
    prevents QGIS from deleting the folder on Windows (uninstall, upgrade).
    """
    logger = _plugin_logger()
    for handler in list(logger.handlers):
        logger.removeHandler(handler)
        handler.close()