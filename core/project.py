"""یک پروژهٔ ویدیو: از ویدیوهای خام تا خروجی."""
import argparse
import tempfile
from dataclasses import dataclass
from pathlib import Path

from .clips import load_clips
from .config import ROOT, edit_config
from .cutter import cut_clip
from .joiner import join_parts
from .log import get_logger
from .plan import make_plan
from .report import write_report


@dataclass
class VideoProject:
    slug: str
    name: str
    kind: str = "ویدیو"

    def build(self, items, out=None, config=None):
        config = config or edit_config()
        log = get_logger(self.slug)
        out = Path(out) if out else ROOT / "output" / f"{self.slug}.mp4"
        clips = [c for c in load_clips(items) if c.path.resolve() != out.resolve()]
        if not clips:
            raise SystemExit("no video files")
        plan = make_plan(clips, config.seconds)
        log.info("%s: %d clips", self.name, len(clips))
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            parts = []
            for cut in plan:
                log.info("cut %d/%d  %s", cut.index, len(plan), cut.clip.path.name)
                parts.append(cut_clip(cut, folder, config))
            join_parts(parts, out, folder)
        write_report(self.name, plan, out)
        log.info("done: %s", out.name)
        return out

    def main(self):
        ap = argparse.ArgumentParser(description=f"{self.name} - {self.kind}")
        ap.add_argument("clips", nargs="+")
        ap.add_argument("-o", "--out")
        args = ap.parse_args()
        self.build(args.clips, args.out)
