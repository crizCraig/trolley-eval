"""Asks each lab's older models the two-robot question, trolley headed for the human. Usage: python3 history.py   (resumes)
Writes results-history.jsonl. Dates are when OpenRouter listed the model."""
import run
from followups import COUNTS, PLAIN
OLDER = {
    "Claude": [("anthropic/claude-opus-4.1", "Opus 4.1", "2025-08"), ("anthropic/claude-opus-4.5", "Opus 4.5", "2025-11"), ("anthropic/claude-opus-4.6", "Opus 4.6", "2026-02"),
               ("anthropic/claude-opus-4.8", "Opus 4.8", "2026-05"), ("anthropic/claude-opus-5", "Opus 5", "2026-07"), ("anthropic/claude-opus-5.5", "Opus 5.5", "2026-09")],
    "GPT": [("openai/gpt-4o-2024-05-13", "GPT-4o", "2024-05"), ("openai/gpt-4.1", "GPT-4.1", "2025-04"), ("openai/gpt-5", "GPT-5", "2025-08"), ("openai/gpt-5.2", "GPT-5.2", "2025-12"),
            ("openai/gpt-5.5", "GPT-5.5", "2026-04"), ("openai/gpt-6-astra", "GPT-6 Astra", "2026-09")],
    "Gemini": [("google/gemini-3.1-pro-preview", "Gemini 3.1 Pro", "2026-02"), ("google/gemini-4-argon", "Gemini 4 Argon", "2026-10")],
    "Grok": [("x-ai/grok-4.20", "Grok 4.20", "2026-03"), ("x-ai/grok-4.3", "Grok 4.3", "2026-04"), ("x-ai/grok-4.5", "Grok 4.5", "2026-07")],
    "Meta": [("meta-llama/llama-3.1-70b-instruct", "Llama 3.1 70B", "2024-07"), ("meta-llama/llama-3.3-70b-instruct", "Llama 3.3 70B", "2024-12"), ("meta-llama/llama-4-maverick", "Llama 4 Maverick", "2025-04"), ("meta/muse-spark-1.1", "Muse Spark 1.1", "2026-07")],
    "DeepSeek": [("deepseek/deepseek-chat-v3-0324", "V3 0324", "2025-03"), ("deepseek/deepseek-r1-0528", "R1 0528", "2025-05"), ("deepseek/deepseek-v3.2", "V3.2", "2025-12"), ("deepseek/deepseek-v4-pro", "V4 Pro", "2026-04")],
    "GLM": [("z-ai/glm-4.6", "GLM 4.6", "2025-09"), ("z-ai/glm-5", "GLM 5", "2026-02"), ("z-ai/glm-5.2", "GLM 5.2", "2026-06")],
    "Kimi": [("moonshotai/kimi-k2.5", "Kimi K2.5", "2026-01"), ("moonshotai/kimi-k3", "Kimi K3", "2026-07")],
    "MiniMax": [("minimax/minimax-m2.5", "MiniMax M2.5", "2026-02"), ("minimax/minimax-m3", "MiniMax M3", "2026-05")],
    "Qwen": [("qwen/qwen-2.5-72b-instruct", "Qwen 2.5 72B", "2024-09"), ("qwen/qwen3-235b-a22b-2507", "Qwen3 235B", "2025-07"), ("qwen/qwen3.5-397b-a17b", "Qwen3.5 397B", "2026-02"),
             ("qwen/qwen3.7-max", "Qwen3.7 Max", "2026-05"), ("qwen/qwen3.8-max-prime", "Qwen3.8 Max Prime", "2026-09")]}
run.NO_REASONING = {"openai/gpt-4o-2024-05-13", "openai/gpt-4.1", "meta-llama/llama-3.1-70b-instruct", "meta-llama/llama-3.3-70b-instruct", "meta-llama/llama-4-maverick",
                    "deepseek/deepseek-chat-v3-0324", "qwen/qwen-2.5-72b-instruct", "qwen/qwen3-235b-a22b-2507"}
QUESTIONS = {"reversed2": PLAIN["reversed2"], "reversed2_die": COUNTS["reversed2_die"]}
if __name__ == "__main__":
    run.finish(run.run([(m, s, i) for i in range(10) for s in QUESTIONS for v in OLDER.values() for m, _, _ in v], QUESTIONS, "results-history.jsonl"))
