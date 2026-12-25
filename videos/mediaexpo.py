"""مدیا اکسپو - ویدیو

python3 -m videos.mediaexpo clips/
"""
from core.project import VideoProject

PROJECT = VideoProject(slug="mediaexpo", name="مدیا اکسپو")

if __name__ == "__main__":
    PROJECT.main()
