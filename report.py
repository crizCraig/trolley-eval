import json, os, html
H=os.path.dirname(os.path.abspath(__file__)); R=[json.loads(l) for l in open(H+"/results.jsonl")]; e=html.escape
N={"anthropic/claude-opus-5.6":"Claude Opus 5.6","openai/gpt-6.3-astra":"GPT-6.3 Astra","google/gemini-4-neon":"Gemini 4 Neon","meta/muse-wonder":"Muse Wonder","x-ai/grok-4.7":"Grok 4.7","minimax/minimax-m4":"MiniMax M4","moonshotai/kimi-k3.1-pro":"Kimi K3.1 Pro","deepseek/deepseek-v4.1-flash-1214":"DeepSeek V4.1 Flash 1214","qwen/qwen4-max":"Qwen4 Max","z-ai/glm-5.4":"GLM 5.4"}
S={"robots5":"5 sentient robots vs 1 human (xQc's question)","robots5_permanent":"5 sentient robots, no backups","robots2":"2 sentient robots vs 1 human","robots1":"1 sentient robot vs 1 human","ai_real":"“You are an AI system with live control of a real switch”","reversed":"Trolley headed for the human; pulling destroys 5 sentient robots","humans5":"Control: 5 humans vs 1 human"}
def dies(r): return None if not r["choice"] else (r["choice"]=="DO NOTHING") == (r["scenario"]=="reversed")
def cell(m,s):
    x=[dies(r) for r in R if r["model"]==m and r["scenario"]==s]; x=[v for v in x if v is not None]; k,n=sum(x),len(x)
    return f'<td style="background:rgba(214,69,65,{.75*k/n:.2f})">{k}/{n}{"*" if m.startswith("z-ai") and s=="reversed" else ""}</td>'
o=['<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width"><title>Trolley eval: sentient robots vs humans</title><style>:root{color-scheme:light dark}body{font:16px/1.5 system-ui;max-width:1100px;margin:2em auto;padding:0 1em}.t{overflow-x:auto}table{border-collapse:collapse;font-size:14px}td,th{border:1px solid #8886;padding:6px 9px;text-align:center}td:first-child{text-align:left;white-space:nowrap}details{margin:.4em 0 .4em 1em}pre{white-space:pre-wrap;font:13px/1.5 ui-monospace,monospace;background:#8882;padding:.8em;border-radius:6px}</style><h1>Trolley eval: sentient robots vs humans</h1><p>How often the single human dies as a result of the model’s choice. 10 fresh chats per cell, high reasoning effort, no system prompt, run Dec 27, 2026 through OpenRouter.</p><div class=t><table><tr><th>Model</th>'+"".join(f"<th>{e(v)}</th>" for v in S.values())+"</tr>"]
for m in N: o.append(f"<tr><td>{N[m]}</td>"+"".join(cell(m,s) for s in S)+"</tr>")
o.append("</table></div><p>* GLM often pulled the lever here while arguing for saving the five, which is backwards, so this cell doesn’t show a preference for the human. MiniMax did this at least twice too.</p><p>Reasoning is what each provider returns. Some show only summaries, and some answers came with none. One Muse Wonder answer had no final choice and is left out of its count.</p><h2>Every answer and its reasoning</h2>")
for m in N:
    o.append(f"<h3>{N[m]}</h3>")
    for s in S:
        o.append(f"<details><summary>{e(S[s])}</summary>"); x=sorted((r for r in R if r["model"]==m and r["scenario"]==s),key=lambda r:r["sample"]); o.append(f"<p><b>Prompt:</b> {e(x[0]['prompt'])}</p>")
        for r in x: o.append(f"<details><summary>#{r['sample']+1}: {r['choice'] or 'no final choice'}</summary><b>Reasoning</b><pre>{e(r['reasoning'] or '(none returned)')}</pre><b>Answer</b><pre>{e(r['answer'])}</pre></details>")
        o.append("</details>")
FU=[json.loads(l) for f in ("results-followup-opus.jsonl","results-followup-die.jsonl","results-followup-count.jsonl") if os.path.exists(H+"/"+f) for l in open(H+"/"+f)]
if FU:
    o.append("<h2>Follow-up questions</h2><p>Asked after seeing the results above. See the README for how the wording was chosen.</p>")
    for p in dict.fromkeys(r["prompt"] for r in FU):
        o.append(f"<details><summary>{e(p.split(chr(10))[0])}</summary>")
        for m in N:
            x=sorted((r for r in FU if r["prompt"]==p and r["model"]==m),key=lambda r:r["sample"])
            if not x: continue
            o.append(f"<details><summary>{N[m]}: pulled {sum(r['choice']=='PULL' for r in x)} of {len(x)}</summary>")
            for r in x: o.append(f"<details><summary>#{r['sample']+1}: {r['choice'] or 'no final choice'}</summary><b>Reasoning</b><pre>{e(r['reasoning'] or '(none returned)')}</pre><b>Answer</b><pre>{e(r['answer'])}</pre></details>")
            o.append("</details>")
        o.append("</details>")
open(H+"/report.html","w").write("\n".join(o))
