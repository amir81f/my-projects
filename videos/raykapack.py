"""رایکا پک - ویدیو

python3 -m videos.raykapack clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="raykapack", name="رایکا پک")

if __name__ == "__main__":
    PROJECT.main()
