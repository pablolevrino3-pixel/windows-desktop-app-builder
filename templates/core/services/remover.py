from __future__ import annotations

import logging
from pathlib import Path


class FileRemover:
    """Base class for file removal. Implementations must require confirmation."""

    def remove(self, path: Path, confirm: bool = False) -> None:
        raise NotImplementedError


class RealFileRemover(FileRemover):
    """Removes files for real and writes a log line for every destructive action."""

    def __init__(self, log_path: Path | None = None) -> None:
        self.log_path = log_path or Path.home() / ".myapp_remove.log"
        logging.basicConfig(
            filename=str(self.log_path),
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
        )

    def remove(self, path: Path, confirm: bool = False) -> None:
        if not confirm:
            raise ValueError("Se requiere confirmación antes de eliminar archivos.")
        if not path.exists():
            raise FileNotFoundError(f"No se encontró: {path}")
        path.unlink(missing_ok=True)
        logging.info("Eliminado: %s", path)


class FakeFileRemover(FileRemover):
    """In-memory remover for tests. Records removals without touching disk."""

    def __init__(self) -> None:
        self.removed: list[Path] = []
        self.confirm_requested: list[Path] = []

    def remove(self, path: Path, confirm: bool = False) -> None:
        if not confirm:
            self.confirm_requested.append(path)
            raise ValueError("Se requiere confirmación antes de eliminar archivos.")
        self.removed.append(path)
