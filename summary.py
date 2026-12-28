"""Prints a table of the main results, plus what each model's provider returned."""
import collections
from data import NAMES, load
rows = load("results.jsonl"); scenarios = list(dict.fromkeys(r["scenario"] for r in rows))
print("cells = PULL / answered"); print("%-26s" % "model", *["%-18s" % s for s in scenarios])
for m, name in NAMES.items():
    x = {s: [r["choice"] for r in rows if r["model"] == m and r["scenario"] == s] for s in scenarios}
    print("%-26s" % name, *["%-18s" % f"{v.count('PULL')}/{len(v)}" for v in x.values()])
print(len(rows), "accepted answers, $%.2f" % sum((r["usage"] or {}).get("cost") or 0 for r in rows))
for m, name in NAMES.items():
    x = [r for r in rows if r["model"] == m]
    print(name, "| reasoning in", sum(bool(r["reasoning"]) for r in x), "/", len(x), "| hosts", dict(collections.Counter(r["provider"] for r in x)), "| finish", dict(collections.Counter(r["finish"] for r in x)))
