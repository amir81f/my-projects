"""توکنیکو - ویدیو

python3 -m videos.tokeniko clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="tokeniko", name="توکنیکو")

if __name__ == "__main__":
    PROJECT.main()
