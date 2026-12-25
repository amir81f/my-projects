"""کرمی - ویدیو

python3 -m videos.karami clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="karami", name="کرمی")

if __name__ == "__main__":
    PROJECT.main()
