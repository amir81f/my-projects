"""فهرست کات: از هر ویدیو کدام تکه برداشته شود."""
from dataclasses import dataclass

from .clips import Clip


@dataclass
class Cut:
    index: int
    clip: Clip
    start: float
    end: float

    @property
    def length(self):
        return self.end - self.start


def make_plan(clips, seconds):
    return [Cut(i, clip, 0.0, min(seconds, clip.duration))
            for i, clip in enumerate(clips, 1)]


def total_length(plan):
    return sum(cut.length for cut in plan)
