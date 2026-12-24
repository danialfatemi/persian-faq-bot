from faqbot import FAQBot
from faqbot.normalizer import normalize, tokenize

bot = FAQBot()


def test_normalize_arabic_letters_and_digits():
    assert normalize("هزينه ارسال ك ۱۲") == "هزینه ارسال ک 12"


def test_normalize_removes_zwnj_and_punctuation():
    assert normalize("می‌خواهم!!؟") == "می خواهم"


def test_tokenize_drops_stopwords():
    assert "از" not in tokenize("پول از حسابم کم شد")


def test_exact_question_is_found():
    a = bot.ask("هزینه ارسال چقدر است؟")
    assert a.found and a.category == "ارسال"


def test_question_with_typo_and_arabic_letters():
    a = bot.ask("رمز عبورم رو فراموش كردم")
    assert a.category == "حساب کاربری"


def test_unrelated_question_gets_fallback():
    a = bot.ask("هوا فردا بارونیه؟")
    assert not a.found


def test_empty_question():
    assert not bot.ask("   ").found
