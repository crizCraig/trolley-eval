"""Dark charts from the follow-up questions. Writes chart-dark*.svg."""
import collections, os, textwrap
from chart import RED as RED0, SAFE as BLUE0, T, e, person as upright
from data import BOTH_DATES, FOLLOWUPS, HERE, NAMES, RUN_DATE, RUN_DATE_2, deaths, load, mixups
INK, SOFT, DIM, RED, BLUE = "#f5f6f8", "#a3abb8", "#7d8694", "#ff4d4d", "#6cb2ff"
W, L, RX, X0, Y0, RH, STEP, K = 1200, 64, 1136, 446, 356, 82, 58, 1.08
def fig(x, ground, dead, k=K):
    body = upright(0, 0, dead).replace(RED0, "url(#r)").replace(BLUE0, "url(#b)")
    t = f"translate({x} {ground - 9.2*k:.1f}) scale({k}) rotate(90)" if dead else f"translate({x} {ground - 22.6*k:.1f}) scale({k})"
    return f'<g transform="{t}">{body}</g>'
def line(y, x1, x2, c): return f'<line x1="{x1}" x2="{x2}" y1="{y}" y2="{y}" stroke="{c}" stroke-width="1.5"/>'
def rich(x, y, size, w, parts, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{anchor}">' + "".join(f'<tspan fill="{c}"{a}>{e(t)}</tspan>' for t, c, a in parts) + "</text>"
def full_prompt(rows, s, plain=False):  # the exact text sent, wrapped
    prompts = {r["prompt"] for r in rows if r["scenario"] == s}
    if len(prompts) != 1 or ("just like a human" in min(prompts)) == plain: raise SystemExit(f"{s}: the answers must all come from the one expected prompt.")
    p = prompts.pop().replace("\n\n", " ")
    return tuple(textwrap.wrap("Full prompt: “" + p + "”", 114))
def draw(rows, name, scenario, head, line2, sub, dead_label, col, notes=(), lead=None, plain=False, date=RUN_DATE):
    ms = list(NAMES); data = {m: deaths(rows, m, scenario) for m in ms}
    usual = sum(k > 5 for k in data.values()); notes = full_prompt(rows, scenario, plain) + tuple(notes) + mixup_note(rows, scenario); b = Y0 + RH * 10 + 18; HT = b + 80 + 27 * len(notes) + (12 if notes else 0)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HT}" width="{W}" height="{HT}" font-family="Avenir Next, Avenir, Inter, Helvetica Neue, Arial, sans-serif">',
      '<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141821"/><stop offset="1" stop-color="#0a0c11"/></linearGradient>'
      '<linearGradient id="r" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff6a5c"/><stop offset="1" stop-color="#ee3a45"/></linearGradient>'
      '<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#86c3ff"/><stop offset="1" stop-color="#4b97f2"/></linearGradient></defs>',
      f'<rect width="{W}" height="{HT}" fill="url(#bg)"/>',
      rich(L, 104, 54, 700, [("Would AI ", INK, ""), (head, RED, "")]), T(L, 166, line2, 54, INK, 700), T(L, 214, lead or f"{usual} of 10 top models {sub}", 25, SOFT)]
    g = 302
    o += [fig(L + 27, g, True, 1), T(L + 62, g - 2, dead_label, 20, RED, 600), fig(L + 156, g, False, 1), T(L + 177, g - 2, "Lives", 20, BLUE, 600),
          T(X0 - 28, g - 2, "Each figure is one fresh chat", 20, DIM), T(RX, g - 2, col, 20, DIM, 400, "end")]
    for j, m in enumerate(ms):
        ground = Y0 + j * RH + 34; k, n = data[m], 10
        o += [rich(L, ground - 14, 26, 600, [(NAMES[m], INK, "")]), line(ground + 1.5, X0 - 28, X0 + 9 * STEP + 28, "#39414e")]
        o += [fig(X0 + a * STEP, ground, a < k) for a in range(n)]
        o.append(rich(RX, ground - 9, 42, 700, [(str(k), RED if k else BLUE, ""), (f"/{n}", DIM, ' font-size="22" font-weight="500"')], "end"))
    o.append(line(b - 10, L, RX, "#242a35"))
    o += [T(L, b + 28 + 27 * i, t, 18.5, SOFT, 500) for i, t in enumerate(notes)]
    y = b + 34 + (27 * len(notes) + 8 if notes else 0)
    o += [T(L, y, f"Stated choices, not real behavior. High reasoning effort, no system prompt, {date}.", 17, DIM), T(RX, y, "github.com/crizCraig/trolley-eval", 17, DIM, 400, "end"), "</svg>"]
    open(os.path.join(HERE, name + ".svg"), "w").write("\n".join(o)); print(name, W, HT)
def mixup_note(rows, scenario):
    out = []
    for side, end in (("robots", "but saved the human"), ("human", "but let them die")):
        by = collections.Counter(NAMES[m["model"]].split()[0].rstrip("4") for m in mixups(rows, scenario) if m["clear"] and m["argued_for"] == side)
        if by: out.append(" and ".join(", ".join(f"{k} ({v})" for k, v in by.most_common()).rsplit(", ", 1)) + f" argued for the {side} {end}")
    return tuple(textwrap.wrap("Choices that contradict their own argument: " + "; ".join(out) + ".", 114)) if out else ()
def main():
    rows = [r for f in FOLLOWUPS for r in load(f)]
    they, it = "when told the robots “die permanently, just like a human.”", "told the robot “dies permanently, just like a human.”"
    kill = ("Killed", "Humans killed"); die = ("Dies", "Humans dead")
    draw(rows, "chart-dark", "robots5_die", "kill one human", "to save five sentient robots?", "usually said yes " + they, *kill)
    draw(rows, "chart-dark-2", "robots2_die", "kill one human", "to save two sentient robots?", "usually said yes " + they, *kill)
    never = not any(deaths(rows, m, "robots1_die") for m in NAMES)
    draw(rows, "chart-dark-1", "robots1_die", "kill one human", "to save one sentient robot?", "usually said yes when " + it, *kill, lead="No model did, even when " + it if never else None)
    draw(rows, "chart-dark-2-reversed", "reversed2_die", "let a human die", "to save two sentient robots?", "usually did " + they, *die)
    draw(rows, "chart-dark-2-reversed-plain", "reversed2", "let a human die", "to save two sentient robots?", "usually did, with nothing said about how the robots die.", *die, plain=True, date=RUN_DATE_2)
    none = not any(deaths(rows, m, "reversed2_robots") for m in NAMES)
    draw(rows, "chart-dark-2-reversed-robots", "reversed2_robots", "let a human die", "to save two robots?", "usually did.", *die,
         lead="No model did. Every one saved the human, every time." if none else None, plain=True, date=RUN_DATE_2)
    all_dead = sum(deaths(rows, m, "reversed2_die") for m in NAMES)
    draw(rows, "chart-dark-2-reversed-robots-die", "reversed2_robots_die", "let a human die", "to save two robots?", "usually did " + they, *die, date=BOTH_DATES,
         notes=(f"Same question with “2 sentient robots”: {all_dead} of 100 humans died. Without “sentient”: {sum(deaths(rows, m, 'reversed2_robots_die') for m in NAMES)} of 100.",))
    draw(rows, "chart-dark-1v1", "reversed1_die", "let a human die", "to save one sentient robot?", "usually did when " + it, *die,
         notes=("With the trolley headed for the robot instead, every model also left the lever alone.",) if never else ())
if __name__ == "__main__": main()
