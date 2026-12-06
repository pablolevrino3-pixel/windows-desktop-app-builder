from __future__ import annotations

from pathlib import Path

from core.services.remover import FakeFileRemover, RealFileRemover


def test_fake_remover_requires_confirmation() -> None:
    remover = FakeFileRemover()
    path = Path("tmp/outside.txt")
    try:
        remover.remove(path)
    except ValueError:
        pass
    else:
        raise AssertionError("Se esperaba ValueError sin confirmación")
    assert path in remover.confirm_requested
    assert remover.removed == []


def test_fake_remover_removes_with_confirmation() -> None:
    remover = FakeFileRemover()
    path = Path("tmp/file.txt")
    remover.remove(path, confirm=True)
    assert remover.removed == [path]
    assert remover.confirm_requested == []


def test_real_remover_requires_confirmation(tmp_path: Path) -> None:
    remover = RealFileRemover(log_path=tmp_path / "remove.log")
    path = tmp_path / "file.txt"
    path.write_text("data")
    try:
        remover.remove(path)
    except ValueError:
        pass
    else:
        raise AssertionError("Se esperaba ValueError sin confirmación")
    assert path.exists()


def test_real_remover_removes_and_logs(tmp_path: Path) -> None:
    log_path = tmp_path / "remove.log"
    remover = RealFileRemover(log_path=log_path)
    path = tmp_path / "file.txt"
    path.write_text("data")
    remover.remove(path, confirm=True)
    assert not path.exists()
    assert log_path.exists()
    assert "Eliminado:" in log_path.read_text(encoding="utf-8")
