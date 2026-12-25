"""خاموش کردن بکاپ خودکار."""
import time

from core import backup


def main():
    if not backup.is_running():
        print("بکاپ روشن نیست.")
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
