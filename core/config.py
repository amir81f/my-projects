"""خواندن settings.json."""
import json
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


@dataclass
class EditConfig:
    seconds: float = 8
    width: int = 1280
    height: int = 720
    fps: int = 25


@dataclass
class BackupConfig:
    minutes: float = 10
    keep: int = 50


def _read():
    path = ROOT / "settings.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def edit_config():
    return EditConfig(**_read().get("edit", {}))


def backup_config():
    return BackupConfig(**_read().get("backup", {}))
