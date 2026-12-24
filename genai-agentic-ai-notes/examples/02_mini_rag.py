"""The RAG steps in plain Python. No API key needed.

The word-count "embedding" below only shows the flow. It matches words, not
meaning. In a real project, use an embedding model and a vector database.
"""
import math
import re
from collections import Counter

DOCUMENTS = [
    {"source": "leave.md", "text": "Employees get 20 days of paid leave each year."},
    {"source": "remote.md", "text": "Employees can work from home two days a week."},
    {"source": "travel.md", "text": "Travel claims must be sent within 30 days."},
]


def embed(text: str) -> Counter:
    return Counter(re.findall(r"[a-z0-9]+", text.lower()))


def cosine(a: Counter, b: Counter) -> float:
    dot = sum(a[word] * b[word] for word in a)
    size = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(
        sum(v * v for v in b.values()))
    return dot / size if size else 0.0


# Ingestion: each short document is already one chunk
INDEX = [{**doc, "vector": embed(doc["text"])} for doc in DOCUMENTS]


def retrieve(question: str, k: int = 1) -> list[dict]:
    query = embed(question)
    return sorted(INDEX, key=lambda d: cosine(query, d["vector"]), reverse=True)[:k]


def build_prompt(question: str, chunks: list[dict]) -> str:
    context = "\n".join(f"[{c['source']}] {c['text']}" for c in chunks)
    return (
        "Answer only from the context. If the answer is not there, say "
        "\"I don't know\". Name the source.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}"
    )


if __name__ == "__main__":
    question = "How many days of paid leave do I get?"
    print(build_prompt(question, retrieve(question)))  # send this to your LLM
