from __future__ import annotations

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication

from core.version import APP_NAME
from ui.main_window import MainWindow


def test_main_window_constructs() -> None:
    app = QApplication.instance() or QApplication([])
    window = MainWindow()
    assert APP_NAME in window.windowTitle()
    window.close()
    app.processEvents()
