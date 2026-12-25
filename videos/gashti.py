"""گشتی - ویدیو

python3 -m videos.gashti clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="gashti", name="گشتی")

if __name__ == "__main__":
    PROJECT.main()
