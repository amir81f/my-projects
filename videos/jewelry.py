"""جواهرات - ویدیو

python3 -m videos.jewelry clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="jewelry", name="جواهرات")

if __name__ == "__main__":
    PROJECT.main()
