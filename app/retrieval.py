from __future__ import annotations

import math
import re
from collections import Counter


def normalize(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z0-9']+", text.lower())


def chunk_text(text: str, chunk_size: int = 55, overlap: int = 10) -> list[str]:
    tokens = normalize(text)
    if not tokens:
        return []

    chunks: list[str] = []
    step = max(chunk_size - overlap, 1)
    for start in range(0, len(tokens), step):
        chunk = tokens[start : start + chunk_size]
        if chunk:
            chunks.append(" ".join(chunk))
        if start + chunk_size >= len(tokens):
            break
    return chunks


def score(query: str, chunk: str) -> float:
    q_counts = Counter(normalize(query))
    c_counts = Counter(normalize(chunk))
    if not q_counts or not c_counts:
        return 0.0

    shared = set(q_counts) & set(c_counts)
    numerator = sum(q_counts[token] * c_counts[token] for token in shared)
    q_norm = math.sqrt(sum(value * value for value in q_counts.values()))
    c_norm = math.sqrt(sum(value * value for value in c_counts.values()))
    if q_norm == 0 or c_norm == 0:
        return 0.0
    return numerator / (q_norm * c_norm)


def top_matches(question: str, chunks: list[dict], limit: int = 3) -> list[dict]:
    ranked = []
    for item in chunks:
        chunk_score = score(question, item["chunk"])
        if chunk_score > 0:
            ranked.append({**item, "score": round(chunk_score, 4)})

    ranked.sort(key=lambda item: item["score"], reverse=True)
    return ranked[:limit]
