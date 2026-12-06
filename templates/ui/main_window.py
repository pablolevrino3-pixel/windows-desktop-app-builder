from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from core.version import APP_NAME, APP_VERSION


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(self.tr(f"{APP_NAME} {APP_VERSION}"))
        self.resize(720, 480)

        central = QWidget(self)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(16)

        title = QLabel(self.tr(APP_NAME), central)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 26px; font-weight: 700;")

        subtitle = QLabel(self.tr("Replace this window with your app."), central)
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        close_button = QPushButton(self.tr("Close"), central)
        close_button.clicked.connect(self.close)

        layout.addStretch()
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(close_button, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addStretch()

        self.setCentralWidget(central)
