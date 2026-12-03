"""Forward the k-reply excuse to the ryns scoring floor.

The bounty allows up to 280 characters for one excuse line. This
builder recounts the staged excuse, runs the gate, and moves the
line into the output directory where the judge reads entry.txt.
"""
import json
import os
import pathlib
import sys

FLOOR = "u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707"
SPAN_MAX = 280


def harvest():
    field = pathlib.Path(__file__).resolve().parent
    return (field / "entry.txt").read_text(encoding="utf-8").strip()


def judge_line(excuse):
    rulings = []
    if excuse == "":
        rulings.append("excuse vanished")
    if len(excuse) > SPAN_MAX:
        rulings.append(f"{len(excuse)} chars beyond {SPAN_MAX}")
    return rulings


def transmit(excuse):
    tower = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    tower.mkdir(parents=True, exist_ok=True)
    signal = tower / "entry.txt"
    signal.write_text(excuse + "\n", encoding="utf-8")
    return signal


def finale():
    excuse = harvest()
    rulings = judge_line(excuse)
    verdict = {
        "floor": FLOOR,
        "excuse": excuse,
        "span": len(excuse),
        "max_span": SPAN_MAX,
        "tokens": len(excuse.split()),
        "rulings": rulings,
        "transmitted": False,
    }
    if not rulings:
        verdict["tower"] = str(transmit(excuse))
        verdict["transmitted"] = True
    print(json.dumps(verdict))
    return 1 if rulings else 0


sys.exit(finale())
