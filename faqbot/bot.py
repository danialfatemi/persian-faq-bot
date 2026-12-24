"""Retrieval-based FAQ assistant.

How it works (in three steps):
1. Every known question in data/faq.json is normalized and turned into a
   TF-IDF vector. We combine word features with character n-grams, so the
   bot still matches questions that have typos or different word endings.
2. A user's question is turned into a vector the same way.
3. Cosine similarity finds the closest known question. If the similarity is
   above a confidence threshold, the matching answer is returned; otherwise
   the bot honestly says it does not know and offers a human contact.

This is the "retrieval" half of a RAG (Retrieval-Augmented Generation)
system. An LLM could later be added on top to rephrase the retrieved answer.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from scipy.sparse import hstack
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .normalizer import normalize, tokenize

DEFAULT_DATA = Path(__file__).resolve().parent.parent / "data" / "faq.json"
FALLBACK = (
    "متأسفم، جواب دقیق این سؤال را نمی‌دانم. "
    "لطفاً با پشتیبانی تماس بگیرید تا یک همکار راهنمایی‌تان کند."
)


@dataclass
class Answer:
    text: str
    score: float
    matched_question: str | None
    category: str | None

    @property
    def found(self) -> bool:
        return self.matched_question is not None


class FAQBot:
    def __init__(self, data_path: Path | str = DEFAULT_DATA, threshold: float = 0.20):
        self.threshold = threshold
        items = json.loads(Path(data_path).read_text(encoding="utf-8"))

        # Each FAQ item can have several phrasings of the same question.
        self.questions: list[str] = []
        self.answer_ids: list[int] = []
        self.items = items
        for idx, item in enumerate(items):
            for q in item["questions"]:
                self.questions.append(q)
                self.answer_ids.append(idx)

        # Word-level features: understands which words matter.
        self.word_vec = TfidfVectorizer(tokenizer=tokenize, token_pattern=None, ngram_range=(1, 2))
        # Character-level features: tolerant to typos and word endings.
        self.char_vec = TfidfVectorizer(preprocessor=normalize, analyzer="char_wb", ngram_range=(2, 4))

        self.matrix = hstack([
            self.word_vec.fit_transform(self.questions),
            self.char_vec.fit_transform(self.questions),
        ]).tocsr()

    def _vector(self, text: str):
        return hstack([self.word_vec.transform([text]), self.char_vec.transform([text])])

    def ask(self, question: str) -> Answer:
        if not normalize(question):
            return Answer("لطفاً سؤال خود را بنویسید.", 0.0, None, None)

        # Divide by 2 because two feature blocks are stacked (keeps score in 0..1).
        scores = cosine_similarity(self._vector(question), self.matrix)[0] / 2
        best = int(scores.argmax())
        score = float(scores[best])

        if score < self.threshold:
            return Answer(FALLBACK, score, None, None)

        item = self.items[self.answer_ids[best]]
        return Answer(item["answer"], score, self.questions[best], item.get("category"))
