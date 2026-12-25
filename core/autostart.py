"""روشن شدن خودکار بکاپ بعد از ورود به سیستم. فقط با اجازهٔ کاربر ساخته می‌شود."""
import os
import plistlib
import sys
from pathlib import Path

from .config import ROOT

NAME = "my-projects-backup"


def entry_path():
    home = Path.home()
    if sys.platform == "darwin":
        return home / "Library" / "LaunchAgents" / f"{NAME}.plist"
    if sys.platform == "win32":
        base = Path(os.environ.get("APPDATA", home / "AppData" / "Roaming"))
        return base / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Startup" / f"{NAME}.cmd"
    return home / ".config" / "autostart" / f"{NAME}.desktop"


def enable():
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    if sys.platform == "darwin":
        path.write_bytes(plistlib.dumps({
            "Label": NAME,
            "ProgramArguments": [sys.executable, "-m", "core.backup"],
            "WorkingDirectory": str(ROOT),
            "RunAtLoad": True,
        }))
    elif sys.platform == "win32":
        exe = Path(sys.executable).with_name("pythonw.exe")
        path.write_text(f'@echo off\nchcp 65001 >nul\ncd /d "{ROOT}"\n'
                        f'start "" "{exe if exe.exists() else sys.executable}" -m core.backup\n',
                        encoding="utf-8")
    else:
        path.write_text(f'[Desktop Entry]\nType=Application\nName={NAME}\nPath={ROOT}\n'
                        f'Exec="{sys.executable}" -m core.backup\n', encoding="utf-8")
    return path


def disable():
    path = entry_path()
    if path.exists():
        path.unlink()
        return True
    return False
