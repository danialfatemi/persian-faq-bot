"""Chat with the bot in the terminal:  python cli.py"""

from faqbot import FAQBot


def main() -> None:
    bot = FAQBot()
    print("دستیار پاسخ‌گو آماده است. برای خروج «خروج» یا exit بنویسید.\n")
    while True:
        try:
            question = input("شما: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if question.lower() in {"exit", "quit", "خروج"}:
            break
        a = bot.ask(question)
        print(f"ربات: {a.text}")
        if a.found:
            print(f"      (سؤال مشابه: «{a.matched_question}» | اطمینان: {a.score:.0%})")
        print()


if __name__ == "__main__":
    main()
