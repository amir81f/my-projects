"""اکسیراز - ویدیو

python3 -m videos.exiraz clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="exiraz", name="اکسیراز")

if __name__ == "__main__":
    PROJECT.main()
