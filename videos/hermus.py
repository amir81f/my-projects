"""هرموس - ویدیو

python3 -m videos.hermus clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="hermus", name="هرموس")

if __name__ == "__main__":
    PROJECT.main()
