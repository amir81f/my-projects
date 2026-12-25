"""سالن زیبایی - ویدیو

python3 -m videos.salon clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="salon", name="سالن زیبایی")

if __name__ == "__main__":
    PROJECT.main()
