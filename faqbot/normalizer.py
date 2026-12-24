"""Persian text normalization.

Persian text typed on different keyboards often mixes Arabic and Persian
characters (for example Arabic "ي" and "ك" instead of Persian "ی" and "ک"),
uses Arabic or Persian digits, and contains diacritics or the zero-width
non-joiner (ZWNJ). Two questions that mean the same thing can therefore look
different to a computer. This module turns all of those variants into one
standard form before the text is compared.
"""

import re

# Arabic letters that should be written with their Persian equivalents.
CHAR_MAP = str.maketrans({
    "ي": "ی", "ى": "ی", "ك": "ک", "ة": "ه", "ۀ": "ه",
    "أ": "ا", "إ": "ا", "آ": "ا", "ؤ": "و",
    # Persian and Arabic-Indic digits -> ASCII digits
    "۰": "0", "۱": "1", "۲": "2", "۳": "3", "۴": "4",
    "۵": "5", "۶": "6", "۷": "7", "۸": "8", "۹": "9",
    "٠": "0", "١": "1", "٢": "2", "٣": "3", "٤": "4",
    "٥": "5", "٦": "6", "٧": "7", "٨": "8", "٩": "9",
})

# Arabic diacritics (harakat) and tatweel carry no meaning for search.
DIACRITICS = re.compile(r"[\u064B-\u065F\u0670\u0640]")
# Everything that is not a letter, digit or space becomes a space.
PUNCTUATION = re.compile(r"[^\w\s]")
SPACES = re.compile(r"\s+")

# Very common words that appear in almost every question and add noise.
STOPWORDS = {
    "و", "در", "به", "از", "که", "را", "با", "این", "آن", "برای", "یا",
    "هم", "تا", "ها", "های", "می", "است", "هست", "ایا", "اگر", "من", "ما",
    "شما", "یک", "رو", "چه", "چی", "لطفا", "سلام", "ممنون",
}


def normalize(text: str) -> str:
    """Return a cleaned, standard version of a Persian sentence."""
    text = text.translate(CHAR_MAP)
    text = DIACRITICS.sub("", text)
    text = text.replace("\u200c", " ")  # ZWNJ: "می‌خواهم" -> "می خواهم"
    text = PUNCTUATION.sub(" ", text)
    text = SPACES.sub(" ", text).strip().lower()
    return text


def tokenize(text: str) -> list[str]:
    """Normalize the text and split it into words without stopwords."""
    return [w for w in normalize(text).split() if w not in STOPWORDS]
