"""تدوین ویدیو.

python3 edit.py                 همهٔ ویدیوهای پوشهٔ clips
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
    folder = ROOT / "clips"
    if not args.clips and not folder.is_dir():
        ap.error("ویدیوها را در پوشهٔ clips بگذار")
    project = projects.get(args.project) or VideoProject("video", "ویدیو")
    project.build(args.clips or [folder], args.out)


if __name__ == "__main__":
    main()
