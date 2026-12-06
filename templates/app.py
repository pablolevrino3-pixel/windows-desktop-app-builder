from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtCore import QLocale, QTranslator
from PySide6.QtWidgets import QApplication

from core.settings import load_settings
from core.version import APP_NAME, APP_VERSION
from ui.main_window import MainWindow


def install_translator(app: QApplication) -> None:
    language = load_settings().get("language", QLocale.system().name()[:2] or "en")
    path = Path(__file__).resolve().parent / "i18n" / f"app_{language}.qm"
    if path.exists():
        translator = QTranslator(app)
        if translator.load(str(path)):
            app.installTranslator(translator)


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setApplicationVersion(APP_VERSION)
    install_translator(app)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
