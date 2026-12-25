"""فلورا - ویدیو

python3 -m videos.flora clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="flora", name="فلورا")

if __name__ == "__main__":
    PROJECT.main()
