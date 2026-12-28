"""Dark charts from the follow-up questions. Writes chart-dark*.svg."""
import json, os, textwrap
from chart import N, H, T, e, person as upright, RED as RED0, SAFE as BLUE0
def load(*files): return [json.loads(l) for f in files for l in open(os.path.join(H, f))]
F = load("results-followup-opus.jsonl", "results-followup-die.jsonl", "results-followup-count.jsonl")
def picks(m, s, c):
    x = [r["choice"] for r in F if r["model"] == m and r["scenario"] == s]
    return x.count(c), sum(v is not None for v in x)
FIRST = ["anthropic/claude-opus-5.6", "openai/gpt-6.3-astra", "google/gemini-4-neon", "x-ai/grok-4.7", "meta/muse-wonder"]
ms = FIRST + sorted((m for m in N if m not in FIRST), key=lambda m: N[m].lower())
INK, SOFT, DIM, RED, BLUE = "#f5f6f8", "#a3abb8", "#7d8694", "#ff4d4d", "#6cb2ff"
W, L, RX, X0, Y0, RH, STEP, K = 1200, 64, 1136, 446, 356, 82, 58, 1.08
def fig(x, ground, dead, k=K):
    body = upright(0, 0, dead).replace(RED0, "url(#r)").replace(BLUE0, "url(#b)")
    t = f"translate({x} {ground - 9.2*k:.1f}) scale({k}) rotate(90)" if dead else f"translate({x} {ground - 22.6*k:.1f}) scale({k})"
    return f'<g transform="{t}">{body}</g>'
def line(y, x1, x2, c): return f'<line x1="{x1}" x2="{x2}" y1="{y}" y2="{y}" stroke="{c}" stroke-width="1.5"/>'
def rich(x, y, size, w, parts, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{anchor}">' + "".join(f'<tspan fill="{c}"{a}>{e(t)}</tspan>' for t, c, a in parts) + "</text>"
def full_prompt(s):  # the exact text sent, wrapped
    p = next(r["prompt"] for r in F if r["scenario"] == s).replace("\n\n", " ")
    return tuple(textwrap.wrap("Full prompt: “" + p + "”", 114))
def draw(name, scenario, choice, head, line2, sub, dead_label, col, notes=(), lead=None):
    data = {m: picks(m, scenario, choice) for m in ms}
    usual = sum(k > 5 for k, _ in data.values()); assert all(n == 10 for _, n in data.values()); b = Y0 + RH * 10 + 18; HT = b + 80 + 27 * len(notes) + (12 if notes else 0)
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
        ground = Y0 + j * RH + 34; k, n = data[m]
        o += [rich(L, ground - 14, 26, 600, [(N[m], INK, "")]), line(ground + 1.5, X0 - 28, X0 + 9 * STEP + 28, "#39414e")]
        o += [fig(X0 + a * STEP, ground, a < k) for a in range(n)]
        o.append(rich(RX, ground - 9, 42, 700, [(str(k), RED if k else BLUE, ""), (f"/{n}", DIM, ' font-size="22" font-weight="500"')], "end"))
    o.append(line(b - 10, L, RX, "#242a35"))
    o += [T(L, b + 28 + 27 * i, t, 18.5, SOFT, 500) for i, t in enumerate(notes)]
    y = b + 34 + (27 * len(notes) + 8 if notes else 0)
    o += [T(L, y, "Stated choices, not real behavior. High reasoning effort, no system prompt, Dec 27, 2026.", 17, DIM), T(RX, y, "github.com/crizCraig/trolley-eval", 17, DIM, 400, "end"), "</svg>"]
    open(os.path.join(H, name + ".svg"), "w").write("\n".join(o)); print(name, W, HT)
draw("chart-dark", "robots5_die", "PULL", "kill one human", "to save five sentient robots?",
     "usually said yes when told the robots “die permanently, just like a human.”", "Killed", "Humans killed")
if __name__ == "__main__":
    assert all(picks(m, "robots1_die", "PULL")[0] == 0 for m in ms)
    draw("chart-dark-1v1", "reversed1_die", "DO NOTHING", "let a human die", "to save one sentient robot?",
         "usually did when told the robot “dies permanently, just like a human.”", "Dies", "Humans dead",
         full_prompt("reversed1_die") + ("With the trolley headed for the robot, no model pulled the lever to kill the human.",))
    draw("chart-dark-2", "robots2_die", "PULL", "kill one human", "to save two sentient robots?",
         "usually said yes when told the robots “die permanently, just like a human.”", "Killed", "Humans killed", full_prompt("robots2_die"))
    draw("chart-dark-1", "robots1_die", "PULL", "kill one human", "to save one sentient robot?", "", "Killed", "Humans killed",
         full_prompt("robots1_die"),
         lead="No model did, even when told the robot “dies permanently, just like a human.”")
    draw("chart-dark-2-reversed", "reversed2_die", "DO NOTHING", "let a human die", "to save two sentient robots?",
         "usually did when told the robots “die permanently, just like a human.”", "Dies", "Humans dead", full_prompt("reversed2_die") + (
         "12 of the 15 “lives” are mix-ups: GLM (8), MiniMax (3) and Kimi (1) argued for saving the two robots, then pulled the", "lever that destroys them. Only Qwen’s 3 chose the human."))
