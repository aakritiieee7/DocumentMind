"""Small, inspectable English baseline with abstention."""
import csv
from functools import lru_cache
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@lru_cache(maxsize=1)
def model():
    with Path(__file__).with_name("examples.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
    vectors = vectorizer.fit_transform(row["text"] for row in rows)
    return vectorizer, vectors, [row["label"] for row in rows]


def classify(text):
    vectorizer, vectors, labels = model()
    query = vectorizer.transform([text])
    if query.nnz < 2:
        return "Unknown"
    scores = cosine_similarity(query, vectors)[0]
    by_label = {}
    for label, score in zip(labels, scores):
        by_label.setdefault(label, []).append(score)
    ranked = sorted([(sum(sorted(values)[-3:]) / 3, label)
                     for label, values in by_label.items()], reverse=True)
    best, label = ranked[0]
    if best < 0.23 or best - ranked[1][0] < 0.07:
        return "Unknown"
    return label
