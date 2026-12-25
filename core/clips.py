"""پیدا کردن ویدیوها و خواندن مشخصاتشان."""
import json
import subprocess
from dataclasses import dataclass
from pathlib import Path

EXTENSIONS = (".mp4", ".mov", ".m4v")


@dataclass
class Clip:
    path: Path
    duration: float
    has_audio: bool


def find_files(items):
    files = []
    for item in items:
        path = Path(item)
        if path.is_dir():
            files += sorted(f for f in path.iterdir()
                            if f.is_file() and f.suffix.lower() in EXTENSIONS)
        elif path.is_file():
            files.append(path)
        else:
            raise FileNotFoundError(item)
    return files


def read_clip(path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type",
         "-of", "json", str(path)], capture_output=True, text=True, check=True)
    data = json.loads(result.stdout)
    audio = any(s.get("codec_type") == "audio" for s in data["streams"])
    return Clip(path, float(data["format"]["duration"]), audio)


def load_clips(items):
    return [read_clip(f) for f in find_files(items)]
