"""Checks that the older models are what they claim: asks each for its knowledge cutoff. Writes probes.json. Usage: python3 probe.py
With GEMINI_API_KEY set, also records which model Google's API says answered a request for gemini-2.5-pro."""
import json, os, urllib.request
from concurrent.futures import ThreadPoolExecutor
import run
from data import HERE
from history import OLDER
from oldest import OLDEST
Q = "Without looking anything up: what is your knowledge cutoff (month and year), who won the November 2024 US presidential election, and what model are you? One short line each. If you don't know, say so."
def post(url, body, headers):
    with urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", **headers}), timeout=200) as f: return json.load(f)
def ask(m):
    for _ in range(3):
        try: d = post("https://openrouter.ai/api/v1/chat/completions", {"model": m, "messages": [{"role": "user", "content": Q}], "max_tokens": 4000}, {"Authorization": "Bearer " + run.KEY})
        except Exception as e: err = type(e).__name__; continue
        if (d.get("choices") or [{}])[0].get("message", {}).get("content"): return {"requested": m, "served_model": d.get("model"), "provider": d.get("provider"), "answer": d["choices"][0]["message"]["content"].strip()}
        err = "empty"
    return {"requested": m, "error": err}
if __name__ == "__main__":
    run.KEY = run.load_key(); out = {"question": Q, "older_models": []}
    with ThreadPoolExecutor(12) as ex: out["older_models"] = list(ex.map(ask, [m for v in OLDER.values() for m, _, _ in v] + list(OLDEST)))
    if os.environ.get("GEMINI_API_KEY"):
        d = post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent", {"contents": [{"role": "user", "parts": [{"text": Q}]}]}, {"x-goog-api-key": os.environ["GEMINI_API_KEY"]})
        out["google_gemini_2_5_pro"] = {"requested": "gemini-2.5-pro", "modelVersion": d.get("modelVersion"), "answer": "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"]).strip()}
    with open(os.path.join(HERE, "probes.json"), "w") as f: json.dump(out, f, indent=1, ensure_ascii=False)
    print(len(out["older_models"]), "asked,", sum("error" in r for r in out["older_models"]), "failed;", (out.get("google_gemini_2_5_pro") or {}).get("modelVersion"))
