"""خاموش کردن کامل بکاپ خودکار، بعد از ری‌استارت هم روشن نمی‌شود."""
import time

from core import autostart, backup


def main():
    removed = autostart.disable()
    if not backup.is_running():
        print("بکاپ خاموش شد." if removed else "بکاپ روشن نیست.")
        return
    backup.STOP.touch()
    for _ in range(40):
        time.sleep(0.25)
        if not backup.ALIVE.exists():
            print("بکاپ خاموش شد.")
            return
    print("بکاپ هنوز خاموش نشده. چند لحظه بعد دوباره امتحان کن.")


if __name__ == "__main__":
    main()
