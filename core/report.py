"""گزارش هر خروجی: چه ویدیویی، از کجا تا کجا."""
import json
import time

from .plan import total_length


def write_report(name, plan, out):
    data = {
        "project": name,
        "date": time.strftime("%Y-%m-%d %H:%M:%S"),
        "output": out.name,
        "seconds": round(total_length(plan), 2),
        "cuts": [{"n": c.index, "file": c.clip.path.name,
                  "start": round(c.start, 2), "end": round(c.end, 2)} for c in plan],
    }
    path = out.with_suffix(".json")
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path
