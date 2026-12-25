"""بکاپ خودکار همین پروژه، هر ۱۰ دقیقه، روی همین کامپیوتر.

بکاپ‌ها در پوشهٔ backups می‌مانند و جایی فرستاده نمی‌شوند. ویدیوها در بکاپ نیستند.
"""
import sys
import time
import zipfile

from .config import ROOT, backup_config
from .log import get_logger

FOLDER = ROOT / "backups"
ALIVE = FOLDER / ".alive"
STOP = FOLDER / ".stop"
SKIP_DIRS = {"backups", "logs", ".git", "__pycache__"}
SKIP_EXT = {".mp4", ".mov", ".m4v"}
TICK = 2


def project_files():
    return [p for p in sorted(ROOT.rglob("*"))
            if p.is_file() and not p.is_symlink()
            and not SKIP_DIRS & set(p.relative_to(ROOT).parts)
            and p.suffix.lower() not in SKIP_EXT]


def snapshot():
    state = {}
    for p in project_files():
        info = p.stat()
        state[str(p)] = (info.st_mtime_ns, info.st_size)
    return state


def make_backup(keep=50):
    FOLDER.mkdir(exist_ok=True)
    name = FOLDER / time.strftime("backup-%Y%m%d-%H%M%S.zip")
    part = name.with_suffix(".part")
    with zipfile.ZipFile(part, "w", zipfile.ZIP_DEFLATED) as z:
        for p in project_files():
            z.write(p, p.relative_to(ROOT))
    part.replace(name)
    for old in sorted(FOLDER.glob("backup-*.zip"))[:-keep]:
        old.unlink()
    return name


def is_running():
    return ALIVE.exists() and time.time() - ALIVE.stat().st_mtime < TICK * 5


def run(minutes=None):
    config = backup_config()
    minutes = minutes or config.minutes
    log = get_logger("backup")
    FOLDER.mkdir(exist_ok=True)
    STOP.unlink(missing_ok=True)
    last, due = None, 0.0
    log.info("backup on, every %g minutes", minutes)
    try:
        while not STOP.exists():
            ALIVE.touch()
            if time.time() >= due:
                due = time.time() + minutes * 60
                try:
                    now = snapshot()
                    if now != last:
                        log.info("saved %s", make_backup(config.keep).name)
                        last = now
                except OSError as error:
                    log.info("backup failed, will retry: %s", error)
            time.sleep(TICK)
    except KeyboardInterrupt:
        pass
    finally:
        ALIVE.unlink(missing_ok=True)
        STOP.unlink(missing_ok=True)
        log.info("backup off")


if __name__ == "__main__":
    if not is_running():
        run(float(sys.argv[1]) if len(sys.argv) > 1 else None)
