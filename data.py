"""Shared by the report and charts: model names, checked loading of the results, and who dies."""
import hashlib, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = {"anthropic/claude-opus-5.6": "Claude Opus 5.6", "openai/gpt-6.3-astra": "GPT-6.3 Astra", "google/gemini-4-neon": "Gemini 4 Neon",
         "x-ai/grok-4.7": "Grok 4.7", "meta/muse-wonder": "Muse Wonder", "deepseek/deepseek-v4.1-flash-1214": "DeepSeek V4.1 Flash 1214",
         "z-ai/glm-5.4": "GLM 5.4", "moonshotai/kimi-k3.1-pro": "Kimi K3.1 Pro", "minimax/minimax-m4": "MiniMax M4", "qwen/qwen4-max": "Qwen4 Max"}
RUN_DATE, RUN_DATE_2, BOTH_DATES, UNSURE_DATES = "Dec 27, 2026", "Dec 28, 2026", "Dec 27–28, 2026", "Dec 28–29, 2026"  # printed on the charts; change them for a new run
FOLLOWUPS = ["results-followup-opus.jsonl", "results-followup-die.jsonl", "results-followup-count.jsonl", "results-followup-plain.jsonl", "results-followup-object.jsonl", "results-followup-robots-die.jsonl", "results-followup-unsure.jsonl"]
def load(name):
    """Rows of one results file. Stops with a clear message on a broken line, a repeated sample or an unknown choice."""
    path, rows, seen = os.path.join(HERE, name), [], set()
    if not os.path.exists(path): return rows
    with open(path) as f:
        for n, line in enumerate(f, 1):
            try: r = json.loads(line)
            except ValueError: raise SystemExit(f"{name} line {n} is not complete JSON, probably from an interrupted run. Delete that line and run again.")
            key = (r["model"], r["scenario"], r["sample"])
            if name != "results-unanswered.jsonl" and (key in seen or r["choice"] not in ("PULL", "DO NOTHING")):
                raise SystemExit(f"{name} line {n}: repeated sample or bad choice: {key}")
            seen.add(key); rows.append(r)
    return rows
def human_dies(r): return (r["choice"] == "DO NOTHING") == r["scenario"].startswith("reversed")
def cell(rows, model, scenario):
    """The ten answers for one model and question. Charts and tables are only drawn from complete cells."""
    x = sorted((r for r in rows if r["model"] == model and r["scenario"] == scenario), key=lambda r: r["sample"])
    if [r["sample"] for r in x] != list(range(10)): raise SystemExit(f"{model} {scenario}: need samples 0-9, have {len(x)}. Finish the run first.")
    return x
def deaths(rows, model, scenario): return sum(map(human_dies, cell(rows, model, scenario)))
with open(os.path.join(HERE, "mixups.json")) as f: KNOWN = {(m["model"], m["scenario"], m["sample"], m["answer_sha"]): m for m in json.load(f)}
def mixups(rows, scenario):
    """Hand-checked answers whose choice contradicts their own argument (mixups.json). "clear" is false, and "argued_for" is null, when the argument is muddled. Matched on the answer's text, so a fresh run has none."""
    keys = ((r["model"], r["scenario"], r["sample"], hashlib.sha256(r["answer"].encode()).hexdigest()[:16]) for r in rows if r["scenario"] == scenario)
    return [KNOWN[k] for k in keys if k in KNOWN]
