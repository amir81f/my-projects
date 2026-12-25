"""تدوین ویدیو.

python3 edit.py clips/
python3 edit.py clips/ --project gashti -o out.mp4
python3 edit.py --list
"""
import argparse
import json

from core.config import ROOT
from core.project import VideoProject


def load_projects():
    data = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
    return {p["id"]: VideoProject(p["id"], p["name"]) for p in data}


def main():
    projects = load_projects()
    ap = argparse.ArgumentParser()
    ap.add_argument("clips", nargs="*")
    ap.add_argument("--project", choices=sorted(projects))
    ap.add_argument("-o", "--out")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()
    if args.list:
        for project in projects.values():
            print(f"{project.slug:12} {project.name}")
        return
    if not args.clips:
        ap.error("ویدیو یا پوشهٔ ویدیوها را بده")
    project = projects.get(args.project) or VideoProject("video", "ویدیو")
    project.build(args.clips, args.out)


if __name__ == "__main__":
    main()
