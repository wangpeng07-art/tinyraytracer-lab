"""Run locally with Python 3. No third-party dependencies."""
from pathlib import Path
import csv
from statistics import median

root = Path(__file__).resolve().parent
def rows(name):
    with (root/name).open(newline="") as f:
        return list(csv.DictReader(f))

raw, summary = rows("raw.csv"), rows("summary.csv")
digest = "1b65755762b191c4ac6e7ddd948b8e539a8bebbb3fbab61144d36f7bef243d99"
if len(raw)!=90 or any(r["sha256"]!=digest for r in raw):
    raise ValueError("Unexpected run count or output digest")
times = {}
for v in ("baseline", "pruned", "dynamic"):
    for t in "124":
        sample = [r for r in raw if (r["variant"],r["threads"]) == (v,t)]
        if sorted(int(r["round"]) for r in sample)!=list(range(10)):
            raise ValueError((v,t))
        times[v,t] = median(float(r["wall_ms"]) for r in sample if r["round"]!="0")
if len(summary)!=9 or {(x["variant"],x["threads"]) for x in summary}!=set(times):
    raise ValueError("Unexpected configurations")
for row in summary:
    t = row["threads"]
    ms = times[row["variant"],t]
    metrics = (ms,786.432/ms,times["baseline",t]/ms,times["baseline","1"]/ms)
    for col, value in zip(("median_ms","MPixels_s","vs_same_threads","vs_serial"),metrics):
        if float(row[col])!=round(value,3):
            raise ValueError((row,col))
print("PASS: 90 digests, 81 measured frames, 9 summaries")
