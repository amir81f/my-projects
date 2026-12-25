"""ویلند - ویدیو

python3 -m videos.viland clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="viland", name="ویلند")

if __name__ == "__main__":
    PROJECT.main()
