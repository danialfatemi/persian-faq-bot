"""Measure how well the bot answers questions it has NOT seen before.

data/test_questions.json holds new phrasings (with typos and slang) and the
category of the correct answer. "Accuracy" = share of questions where the
bot picked an answer from the correct category. Off-topic questions should
get the fallback answer instead.

Run:  python evaluate.py
"""

import json
from pathlib import Path

from faqbot import FAQBot


def main() -> None:
    bot = FAQBot()
    tests = json.loads(Path("data/test_questions.json").read_text(encoding="utf-8"))
    correct = 0
    for t in tests:
        a = bot.ask(t["question"])
        expected = t["category"]  # None means: the bot should say "I don't know"
        ok = (a.category == expected) if expected else (not a.found)
        correct += ok
        mark = "✔" if ok else "✘"
        print(f"{mark} {a.score:.2f}  {t['question']}  ->  {a.category or 'بدون پاسخ'}")
    print(f"\nدقت: {correct}/{len(tests)} = {correct / len(tests):.0%}")


if __name__ == "__main__":
    main()
