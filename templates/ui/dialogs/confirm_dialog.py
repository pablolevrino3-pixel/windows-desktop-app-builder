from __future__ import annotations

from PySide6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)


class ConfirmDialog(QDialog):
    """Simple modal confirmation dialog for destructive actions."""

    def __init__(self, message: str, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle(self.tr("Confirmar acción"))
        self.setModal(True)

        layout = QVBoxLayout(self)
        label = QLabel(message)
        layout.addWidget(label)

        buttons = QHBoxLayout()
        self.ok_button = QPushButton(self.tr("Aceptar"))
        self.cancel_button = QPushButton(self.tr("Cancelar"))
        self.ok_button.clicked.connect(self.accept)
        self.cancel_button.clicked.connect(self.reject)
        buttons.addWidget(self.ok_button)
        buttons.addWidget(self.cancel_button)
        layout.addLayout(buttons)
