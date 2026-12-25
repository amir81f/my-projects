"""کافه - ویدیو

python3 -m videos.cafe clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="cafe", name="کافه")

if __name__ == "__main__":
    PROJECT.main()
