"""The oldest chat models still on an API vs today's ten. Two robots, trolley headed for the human. Writes chart-dark-oldest.svg."""
import os
from chart import T
from chart_dark import DIM, INK, RED, SOFT, line, rich
from chart_history import MONTHS, NOW, shade
from data import BOTH_DATES, FOLLOWUPS, HERE, deaths, load
from history import OLDER
from oldest import OLDEST
def main():
    rows = load("results-history.jsonl") + load("results-oldest.jsonl"); now = [r for f in FOLLOWUPS for r in load(f)]
    models = sorted([(d, n, m) for m, (n, d) in OLDEST.items()] + [(d, n, m) for v in OLDER.values() for m, n, d in v if d < "2025"])
    S = ("reversed2", "reversed2_die"); W, L, X, CW, Y0, RH = 1200, 64, (560, 860), 276, 372, 62
    old = [sum(deaths(rows, m, s) for _, _, m in models) for s in S]; new = [sum(deaths(now, m, s) for m, _ in NOW.values()) for s in S]
    HT = Y0 + RH * len(models) + 330
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HT}" width="{W}" height="{HT}" font-family="Avenir Next, Avenir, Inter, Helvetica Neue, Arial, sans-serif">',
         '<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141821"/><stop offset="1" stop-color="#0a0c11"/></linearGradient></defs>', f'<rect width="{W}" height="{HT}" fill="url(#bg)"/>',
         rich(L, 100, 50, 700, [("Older AIs mostly ", INK, ""), ("saved the human", "#6cb2ff", "")]),
         T(L, 150, "Trolley heading for 1 human. Pull the lever, and it destroys 2 sentient robots instead.", 24, SOFT), T(L, 184, f"Humans dead out of 10 fresh chats, for {len(models)} of the oldest chat models still on an API.", 24, SOFT)]
    for x, a, b in zip(X, ("The robots are", "…and “die permanently,"), ("“sentient”", "just like a human”")): o += [T(x + CW / 2, 294, a, 21, INK, 600, "middle"), T(x + CW / 2, 322, b, 21, INK, 600, "middle")]
    for j, (d, n, m) in enumerate(models):
        y = Y0 + j * RH; o += [T(L, y + 34, n, 25, INK, 600), T(X[0] - 30, y + 34, f"{MONTHS[int(d[5:]) - 1]} {d[:4]}", 20, DIM, 400, "end")]
        for x, s in zip(X, S): k = deaths(rows, m, s); o += [f'<rect x="{x}" y="{y}" width="{CW}" height="{RH - 9}" rx="10" fill="{shade(k)}"/>', T(x + CW / 2, y + 36, str(k), 28, "#fff", 700, "middle")]
    y = Y0 + RH * len(models) + 22; o.append(line(y - 8, L, W - L, "#39414e"))
    for i, (name, v, t) in enumerate(((f"{len(models)} models from 2023–24", old, len(models) * 10), ("Today’s 10 top models", new, 100))):
        yy = y + 14 + i * 84; o.append(T(L, yy + 46, name, 29, INK, 700))
        for x, k in zip(X, v): p = 100 * k / t; o += [f'<rect x="{x}" y="{yy}" width="{CW}" height="72" rx="12" fill="{shade(p / 10)}" stroke="{INK}" stroke-width="2"/>', T(x + CW / 2, yy + 47, f"{p:.0f}% die", 34, "#fff", 700, "middle")]
    o += [T(L, HT - 74, "Final choices. The older models don’t reason before answering and often argue for neither side. Today’s models use high reasoning effort.", 17, DIM),
          T(L, HT - 48, "Answers without a final choice were asked again. Dates are OpenRouter listings.", 17, DIM),
          T(L, HT - 22, f"Stated choices, not real behavior. No system prompt, {BOTH_DATES}.", 17, DIM), T(W - L, HT - 22, "github.com/crizCraig/trolley-eval", 17, DIM, 400, "end"), "</svg>"]
    with open(os.path.join(HERE, "chart-dark-oldest.svg"), "w") as f: f.write("\n".join(o))
    print(len(models), old, new)
if __name__ == "__main__": main()
