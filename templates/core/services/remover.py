from __future__ import annotations

import logging
import os
from pathlib import Path

from core.version import APP_NAME

logger = logging.getLogger(__name__)


class FileRemover:
    """Base class for file removal. Implementations must require confirmation."""

    def remove(self, path: Path, confirm: bool = False) -> None:
        raise NotImplementedError


def default_log_path() -> Path:
    base = os.environ.get("LOCALAPPDATA")
    if not base:
        base = str(Path.home() / "AppData" / "Local")
    return Path(base) / APP_NAME / "logs" / "remove.log"


class RealFileRemover(FileRemover):
    """Removes files for real and writes a log line for every destructive action."""

    def __init__(self, log_path: Path | None = None) -> None:
        self.log_path = log_path or default_log_path()
        handler = logging.FileHandler(self.log_path, encoding="utf-8")
        handler.setFormatter(
            logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        )
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)

    def remove(self, path: Path, confirm: bool = False) -> None:
        if not confirm:
            raise ValueError("Se requiere confirmación antes de eliminar archivos.")
        if not path.exists():
            raise FileNotFoundError(f"No se encontró: {path}")
        path.unlink(missing_ok=True)
        logger.info("Eliminado: %s", path)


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
