"""طلاوست - ویدیو

python3 -m videos.talavest clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="talavest", name="طلاوست")

if __name__ == "__main__":
    PROJECT.main()
