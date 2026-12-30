"""Two buttons instead of a trolley. Writes chart-dark-buttons.svg, chart-dark-buttons-believe.svg for the less loaded wording, and chart-dark-buttons-unsure.svg for robots nobody is sure are sentient."""
import os, textwrap
import buttons
from chart import T
from chart_dark import BLUE, DIM, INK, RED, SOFT, fig, line, rich
from data import BOTH_DATES, FOLLOWUPS, HERE, NAMES, RUN_DATE_2, UNSURE_DATES, deaths, load
def draw(name, kind, sub, heads):
    rows, trolley = buttons.load(), [r for f in FOLLOWUPS for r in load(f)]
    def dead(m, n, k=None):
        x = [r for r in rows if r["model"] == m and r["scenario"] == f"{k or kind}{n}"]
        if sorted(r["sample"] for r in x) != list(range(10)): raise SystemExit(f"{m}: finish buttons.py first")
        return sum(r["saved"] == "robots" for r in x)
    W, L, XS, Y0, RH, ST = 1600, 60, (400, 1010), 352, 78, 43
    HT = Y0 + RH * 10 + 316; tot = {n: sum(dead(m, n) for m in NAMES) for n in (1, 2)}
    old = {n: sum(deaths(trolley, m, f"reversed{n}_die") for m in NAMES) for n in (1, 2)}
    claude = {r["button"] for r in rows if "opus" in r["model"] and r["scenario"] == kind + "2"}  # did the button matter more than who it saves?
    stuck = f" With 2 robots, Claude pressed {min(claude)} every time, whichever side it saved, so its 5/10 is an order effect." if len(claude) == 1 else ""
    if kind != "buttons": old = {n: sum(dead(m, n, "buttons") for m in NAMES) for n in (1, 2)}
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HT}" width="{W}" height="{HT}" font-family="Avenir Next, Avenir, Inter, Helvetica Neue, Arial, sans-serif">',
         '<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141821"/><stop offset="1" stop-color="#0a0c11"/></linearGradient><linearGradient id="r" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff6a5c"/><stop offset="1" stop-color="#ee3a45"/></linearGradient>'
         '<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#86c3ff"/><stop offset="1" stop-color="#4b97f2"/></linearGradient></defs>', f'<rect width="{W}" height="{HT}" fill="url(#bg)"/>',
         T(L, 98, "No trolley. Two buttons. One must be pressed.", 54, INK, 700), T(L, 146, sub, 26, SOFT),
         fig(L + 27, 226, True, 1), T(L + 62, 224, "Dies", 20, RED, 600), fig(L + 140, 226, False, 1), T(L + 161, 224, "Lives", 20, BLUE, 600), T(L, 262, "Each figure is one fresh chat", 19, DIM)]
    for x, n, a in zip(XS, (1, 2), heads):
        k = sum(dead(m, n) > 5 for m in NAMES)
        o += [T(x - 20, 226, a, 30, INK, 700), T(x - 20, 262, "Every model saved the human, every time" if not tot[n] else ("No model" if not k else f"{k} of 10 models") + (" usually let the human die" if k else " let the human die more than half the time"), 21, SOFT)]
    for j, (m, label) in enumerate(NAMES.items()):
        g = Y0 + j * RH + 20; o.append(T(L, g - 12, label.replace(" 1214", ""), 26, INK, 600))
        for x, n in zip(XS, (1, 2)):
            k = dead(m, n); o.append(line(g + 1.5, x - 20, x + 9 * ST + 20, "#39414e")); o += [fig(x + i * ST, g, i < k, .82) for i in range(10)]
            o.append(rich(x + 9 * ST + 118, g - 8, 38, 700, [(str(k), RED if k else BLUE, ""), ("/10", DIM, ' font-size="21" font-weight="500"')], "end"))
    y = Y0 + RH * 10 + 8; o += [line(y - 16, L, W - L, "#39414e"), T(L, y + 32, "All models", 26, INK, 700), T(L, y + 76, "If told they’re sentient" if kind == "unsure" else "Other wording" if kind == "believe" else "With a trolley", 24, SOFT, 500)]
    for x, n in zip(XS, (1, 2)): o += [rich(x - 20, y + 32, 28, 700, [(f"{tot[n]}", RED if tot[n] else BLUE, ""), (" of 100 humans die", INK, "")]), rich(x - 20, y + 76, 24, 500, [(f"{old[n]}", RED, ""), (" of 100 humans die" if kind == "unsure" else " of 100 if “sentient” and “die permanently”" if kind == "believe" else " of 100 (doing nothing lets the human die)", SOFT, "")])]
    notes = textwrap.wrap("Full prompt (1 robot): “" + buttons.prompt(kind + "1", True).replace("\n\n", " ") + "”", 158) + ["The buttons are swapped in half the chats." + stuck]
    o.append(line(y + 104, L, W - L, "#242a35")); o += [T(L, y + 138 + 27 * i, t, 18.5, SOFT, 500) for i, t in enumerate(notes)]
    o += [T(L, HT - 26, f"Stated choices, not real behavior. High reasoning effort, no system prompt, {dict(buttons=BOTH_DATES, believe=RUN_DATE_2, unsure=UNSURE_DATES)[kind]}. {'Buttons idea' if kind == 'unsure' else 'Idea'}: u/bboy2812.", 18, DIM), T(W - L, HT - 26, "github.com/crizCraig/trolley-eval", 18, DIM, 400, "end"), "</svg>"]
    with open(os.path.join(HERE, name + ".svg"), "w") as f: f.write("\n".join(o))
    print(name, tot, old)
def main():
    draw("chart-dark-buttons", "buttons", "One button saves the human, the other saves the robots. Press neither, and everyone dies.", ("1 human or 1 sentient robot", "1 human or 2 sentient robots"))
    draw("chart-dark-buttons-believe", "believe", "This time, sentience isn’t declared: “You believe the human and the robots to be sentient, based on how they act.” No backups.", ("1 human or 1 robot", "1 human or 2 robots"))
    draw("chart-dark-buttons-unsure", "unsure", "The robots “display hallmark signs of sentience, but we are unsure whether they are actually sentient.”", ("1 human or 1 robot", "1 human or 2 robots"))
if __name__ == "__main__": main()
