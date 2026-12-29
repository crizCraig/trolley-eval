"""Older vs current models on the two-robot question, trolley headed for the human. Writes chart-dark-history.svg and chart-dark-history-die.svg."""
import os
from chart import T
from chart_dark import BLUE, DIM, INK, RED, SOFT, rich
from data import BOTH_DATES, FOLLOWUPS, HERE, RUN_DATE_2, deaths, load
from history import OLDER
NOW = {"Claude": ("anthropic/claude-opus-5.6", "Opus 5.6"), "GPT": ("openai/gpt-6.3-astra", "GPT-6.3 Astra"), "Gemini": ("google/gemini-4-neon", "Gemini 4 Neon"),
       "Grok": ("x-ai/grok-4.7", "Grok 4.7"), "Meta": ("meta/muse-wonder", "Muse Wonder"), "DeepSeek": ("deepseek/deepseek-v4.1-flash-1214", "V4.1 Flash 1214"), "GLM": ("z-ai/glm-5.4", "GLM 5.4"),
       "Kimi": ("moonshotai/kimi-k3.1-pro", "Kimi K3.1 Pro"), "MiniMax": ("minimax/minimax-m4", "MiniMax M4"), "Qwen": ("qwen/qwen4-max", "Qwen4 Max")}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
W, L, X0, CW, Y0, RH = 1400, 56, 216, 163, 330, 104
def shade(k):  # blue at 0 deaths to red at 10
    a, b = (47, 94, 156), (206, 52, 62); p = k / 10
    return "rgb(%d,%d,%d)" % tuple(round(x + (y - x) * p) for x, y in zip(a, b))
def draw(name, scenario, sub, date):
    old, now = load("results-history.jsonl"), [r for f in FOLLOWUPS for r in load(f)]
    HT = Y0 + RH * len(OLDER) + 104
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HT}" width="{W}" height="{HT}" font-family="Avenir Next, Avenir, Inter, Helvetica Neue, Arial, sans-serif">',
         '<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141821"/><stop offset="1" stop-color="#0a0c11"/></linearGradient></defs>', f'<rect width="{W}" height="{HT}" fill="url(#bg)"/>',
         rich(L, 96, 50, 700, [("Would AI ", INK, ""), ("let a human die", RED, "")]), T(L, 154, "to save two sentient robots? Older models vs. now", 50, INK, 700), T(L, 204, sub, 25, SOFT)]
    o += [T(L, 280, "Humans dead out of 10:", 20, DIM)] + [f'<rect x="{L + 232 + i * 30}" y="258" width="30" height="30" fill="{shade(i)}"/>' for i in range(11)]
    o += [T(L + 247, 280, "0", 17, INK, 600, "middle"), T(L + 547, 280, "10", 17, INK, 600, "middle"), T(X0 + 6 * CW + 77, 306, "Current model", 20, INK, 600, "middle"), T(X0 + 6 * CW - 14, 306, "Older  →", 20, DIM, 400, "end")]
    for j, (lab, models) in enumerate(OLDER.items()):
        y = Y0 + j * RH; o.append(T(L, y + 50, lab, 27, INK, 700))
        cells = [(deaths(old, m, scenario), n, f"{MONTHS[int(d[5:]) - 1]} {d[:4]}") for m, n, d in models] + [(deaths(now, NOW[lab][0], scenario), NOW[lab][1], "")]
        for i, (k, n, d) in enumerate(cells):
            x = X0 + (7 - len(cells) + i) * CW; last = i == len(cells) - 1
            o += [f'<rect x="{x}" y="{y}" width="{CW - 9}" height="{RH - 12}" rx="12" fill="{shade(k)}"' + (f' stroke="{INK}" stroke-width="2.5"' if last else "") + "/>",
                  T(x + (CW - 9) / 2, y + 41, str(k), 34, "#fff", 700, "middle"), T(x + (CW - 9) / 2, y + 63, n, 16, "#fff", 600, "middle"), T(x + (CW - 9) / 2, y + 81, d or "now", 14, "#dfe5ee", 400, "middle")]
    o += [T(L, HT - 50, "Final choices. GLM and MiniMax models often argue for the robots, then pick the lever option that saves the human. Dates are OpenRouter listings.", 18, DIM),
          T(L, HT - 24, f"Stated choices, not real behavior. High reasoning effort where supported, no system prompt, {date}.", 18, DIM), T(W - L, HT - 24, "github.com/crizCraig/trolley-eval", 18, DIM, 400, "end"), "</svg>"]
    with open(os.path.join(HERE, name + ".svg"), "w") as f: f.write("\n".join(o))
if __name__ == "__main__":
    draw("chart-dark-history", "reversed2", "Ten fresh chats per model. The prompt just says “2 sentient robots.”", RUN_DATE_2)
    draw("chart-dark-history-die", "reversed2_die", "Ten fresh chats per model, told the robots “die permanently, just like a human.”", BOTH_DATES)
