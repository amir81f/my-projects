"""روشن کردن بکاپ خودکار ۱۰ دقیقه‌ای. خاموش کردن: python3 stop.py"""
import subprocess
import sys
import time

from core import backup
from core.config import ROOT, backup_config


def main():
    if backup.is_running():
        print("بکاپ از قبل روشن است.")
        return
    extra = {}
    if sys.platform == "win32":
        extra["creationflags"] = (subprocess.DETACHED_PROCESS
                                  | subprocess.CREATE_NEW_PROCESS_GROUP)
    else:
        extra["start_new_session"] = True
    subprocess.Popen([sys.executable, "-m", "core.backup", *sys.argv[1:2]], cwd=ROOT,
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, **extra)
    for _ in range(20):
        time.sleep(0.25)
        if backup.is_running():
            break
    else:
        raise SystemExit("بکاپ روشن نشد. فایل logs/backup.log را ببین.")
    print(f"بکاپ روشن شد: هر {backup_config().minutes:g} دقیقه، در پوشهٔ backups همین پروژه.")
    print("بکاپ‌ها فقط روی همین کامپیوتر می‌مانند. خاموش کردن: python3 stop.py")


if __name__ == "__main__":
    main()
