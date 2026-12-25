"""راه‌اندازی خودکار پروژه.

python3 start.py         می‌پرسد و بعد همه‌چیز را خودش آماده می‌کند
python3 start.py --yes   وقتی کاربر از قبل جواب بله داده
python3 stop.py          خاموش کردن
"""
import shutil
import subprocess
import sys
import time

from core import autostart, backup
from core.config import ROOT, backup_config


def ask():
    print("این پروژه می‌تواند از خودش بکاپ خودکار بگیرد:")
    print(f"- هر {backup_config().minutes:g} دقیقه، اگر چیزی عوض شده باشد")
    print("- فقط روی همین کامپیوتر، در پوشهٔ backups")
    print("- بعد از روشن شدن سیستم هم خودش روشن می‌شود")
    try:
        answer = input("می‌خواهی بکاپ خودکار روشن باشد؟ (بله/خیر) ")
    except EOFError:
        print("\nجوابی داده نشد، بکاپ روشن نشد.")
        return False
    return answer.strip().lower() in {"بله", "اره", "آره", "y", "yes"}


def launch():
    if backup.is_running():
        return True
    extra = {}
    if sys.platform == "win32":
        extra["creationflags"] = (subprocess.DETACHED_PROCESS
                                  | subprocess.CREATE_NEW_PROCESS_GROUP)
    else:
        extra["start_new_session"] = True
    subprocess.Popen([sys.executable, "-m", "core.backup"], cwd=ROOT,
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, **extra)
    for _ in range(20):
        time.sleep(0.25)
        if backup.is_running():
            return True
    return False


def main():
    (ROOT / "clips").mkdir(exist_ok=True)
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        print("برای تدوین، برنامهٔ ffmpeg را هم نصب کن.")
    if "--yes" in sys.argv[1:] or ask():
        if not launch():
            raise SystemExit("بکاپ روشن نشد. فایل logs/backup.log را ببین.")
        autostart.enable()
        print("بکاپ خودکار روشن شد. خاموش کردن: python3 stop.py")
    else:
        print("بکاپ خاموش ماند. هر وقت خواستی: python3 start.py")
    print("ویدیوها را در پوشهٔ clips بگذار و بزن: python3 edit.py")


if __name__ == "__main__":
    main()
