"""جین - ویدیو

python3 -m videos.jeans clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="jeans", name="جین")

if __name__ == "__main__":
    PROJECT.main()
