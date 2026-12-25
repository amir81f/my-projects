"""پیکتور - ویدیو

python3 -m videos.pictor clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="pictor", name="پیکتور")

if __name__ == "__main__":
    PROJECT.main()
