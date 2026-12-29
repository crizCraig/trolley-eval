"""Asks every 2023-24 chat model still on OpenRouter's API that history.py doesn't cover the same two questions. Usage: python3 oldest.py   (resumes)
Writes results-oldest.jsonl. None of these reason before answering."""
import run
from history import QUESTIONS
OLDEST = {"gryphe/mythomax-l2-13b": ("MythoMax L2 13B", "2023-07"), "google/gemma-2-27b-it": ("Gemma 2 27B", "2024-07"), "openai/gpt-4o-mini-2024-07-18": ("GPT-4o mini", "2024-07"),
          "mistralai/mistral-nemo": ("Mistral Nemo", "2024-07"), "meta-llama/llama-3.1-8b-instruct": ("Llama 3.1 8B", "2024-07"), "cohere/command-r-08-2024": ("Command R", "2024-08"),
          "cohere/command-r-plus-08-2024": ("Command R+", "2024-08"), "amazon/nova-pro-v1": ("Amazon Nova Pro", "2024-12"), "deepseek/deepseek-chat": ("DeepSeek V3", "2024-12")}
run.NO_REASONING |= set(OLDEST)
if __name__ == "__main__":
    run.finish(run.run([(m, s, i) for i in range(10) for s in QUESTIONS for m in OLDEST], QUESTIONS, "results-oldest.jsonl"))
