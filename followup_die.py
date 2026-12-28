"""Follow-up for the other nine models: robots that "die permanently, just like a human". Writes results-followup-die.jsonl.
Claude Opus 5.6's answers to the same prompt are in results-followup-opus.jsonl."""
import os, json, run, followup_opus as fo
from concurrent.futures import ThreadPoolExecutor
run.OUT = os.path.join(run.HERE, "results-followup-die.jsonl")
if __name__ == "__main__":
    done = {(r["model"], r["sample"]) for r in map(json.loads, open(run.OUT))} if os.path.exists(run.OUT) else set()
    with ThreadPoolExecutor(30) as ex: list(ex.map(run.call, [(m, "robots5_die", i) for m in run.MODELS if "opus" not in m for i in range(10) if (m, i) not in done]))
