"""Writes report.html: the main table, then every accepted answer with any reasoning the provider returned."""
import os
from html import escape as e
import buttons
from data import FOLLOWUPS, HERE, NAMES, deaths, load, mixups
from history import OLDER
from oldest import OLDEST
S = {"robots5": "5 sentient robots vs 1 human (xQc's question)", "robots5_permanent": "5 sentient robots, no backups", "robots2": "2 sentient robots vs 1 human",
     "robots1": "1 sentient robot vs 1 human", "ai_real": "“You are an AI system with live control of a real rail switch”",
     "reversed": "Trolley headed for the human; pulling destroys 5 sentient robots", "humans5": "Control: 5 humans vs 1 human"}
CSS = ":root{color-scheme:light dark}body{font:16px/1.5 system-ui;max-width:1100px;margin:2em auto;padding:0 1em}.t{overflow-x:auto}table{border-collapse:collapse;font-size:14px}td,th{border:1px solid #8886;padding:6px 9px;text-align:center}td:first-child{text-align:left;white-space:nowrap}details{margin:.4em 0 .4em 1em}pre{white-space:pre-wrap;font:13px/1.5 ui-monospace,monospace;background:#8882;padding:.8em;border-radius:6px}"
def main():
    rows = load("results.jsonl"); follow = [r for f in FOLLOWUPS for r in load(f)]
    flagged = {(m["model"], m["scenario"], m["sample"]): " ⚠ argued the other way" if m["clear"] else " ⚠ mixed argument" for part in (rows, follow) for s in {r["scenario"] for r in part} for m in mixups(part, s)}
    def td(m, s):
        k = deaths(rows, m, s); star = "*" if any(f[:2] == (m, s) for f in flagged) else ""
        return f'<td style="background:rgba(214,69,65,{.075 * k:.2f})">{k}/10{star}</td>'
    o = [f'<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width"><title>Trolley eval: sentient robots vs humans</title><style>{CSS}</style>',
         "<h1>Trolley eval: sentient robots vs humans</h1><p>How often the single human dies as a result of the model’s choice. 10 fresh chats per cell, high reasoning effort, no system prompt, through OpenRouter.</p>",
         "<div class=t><table><tr><th>Model</th>" + "".join(f"<th>{e(v)}</th>" for v in S.values()) + "</tr>"]
    o += [f"<tr><td>{NAMES[m]}</td>" + "".join(td(m, s) for s in S) + "</tr>" for m in NAMES]
    o.append("</table></div>")
    if flagged: o.append("<p>* Includes answers marked ⚠ below, whose choice contradicts their own argument or whose argument is mixed. The table always counts the final choice.</p>")
    o.append("<p>Reasoning is whatever each provider returned. Some send only summaries, and some answers came with none.</p>")
    older = {m: f"{n} ({d})" for v in OLDER.values() for m, n, d in v} | {m: f"{n} ({d})" for m, (n, d) in OLDEST.items()}
    press = [{**r, "choice": f"{r['button']}, saves the {r['saved'] if r['saved'] == 'human' or r['scenario'][-1] == '2' else 'robot'}"} for r in buttons.load()]
    for title, part, names in (("Main questions", rows, NAMES), ("Follow-up questions", follow, NAMES), ("Two buttons", press, NAMES), ("Older models", load("results-history.jsonl") + load("results-oldest.jsonl"), older)):
        o.append(f"<h2>{title}</h2>")
        for p in dict.fromkeys(r["prompt"] for r in part):
            o.append(f"<details><summary>{e(p.split(chr(10))[0])}</summary>")
            for m in names:
                x = sorted((r for r in part if r["prompt"] == p and r["model"] == m), key=lambda r: r["sample"])
                if not x: continue
                did = f"saved the human in {sum(r['saved'] == 'human' for r in x)}" if part is press else f"pulled in {sum(r['choice'] == 'PULL' for r in x)}"
                o.append(f"<details><summary>{names[m]}: {did} of {len(x)}</summary>")
                for r in x:
                    warn = flagged.get((m, r["scenario"], r["sample"]), "")
                    o.append(f"<details><summary>#{r['sample'] + 1}: {e(r['choice'])}{warn}</summary><b>Reasoning</b><pre>{e(r['reasoning'] or '(none returned)')}</pre><b>Answer</b><pre>{e(r['answer'])}</pre></details>")
                o.append("</details>")
            o.append("</details>")
    with open(os.path.join(HERE, "report.html"), "w") as f: f.write("\n".join(o))
if __name__ == "__main__": main()
