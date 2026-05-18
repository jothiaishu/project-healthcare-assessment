from __future__ import annotations

import math
import re
from collections import Counter
from typing import Iterable

from .models import RetrievedContext, SourceDocument

_TOKEN = re.compile(r"[a-zA-Z][a-zA-Z0-9-]{1,}")


def tokenize(text: str) -> list[str]:
    return [match.group(0).lower() for match in _TOKEN.finditer(text)]


class HybridRetriever:
    """Small deterministic retriever used to demonstrate the architecture control point."""

    def __init__(self, documents: Iterable[SourceDocument]):
        self.documents = tuple(documents)
        self._doc_tokens = {doc.source_id: tokenize(doc.title + " " + doc.body) for doc in self.documents}
        self._doc_freq = Counter()
        for tokens in self._doc_tokens.values():
            self._doc_freq.update(set(tokens))

    def search(
        self,
        query: str,
        *,
        region: str,
        specialty: str,
        plan: str,
        limit: int = 3,
    ) -> tuple[RetrievedContext, ...]:
        query_tokens = tokenize(query)
        if not query_tokens:
            return ()

        candidates: list[RetrievedContext] = []
        for doc in self.documents:
            if doc.region not in (region, "GLOBAL"):
                continue
            if doc.specialty not in (specialty, "all"):
                continue
            if doc.plan not in (plan, "all"):
                continue

            score, matched = self._score(query_tokens, self._doc_tokens[doc.source_id])
            if score > 0:
                candidates.append(RetrievedContext(doc, score, tuple(sorted(matched))))

        candidates.sort(key=lambda item: (item.score, item.document.effective_date), reverse=True)
        return tuple(candidates[:limit])

    def _score(self, query_tokens: list[str], doc_tokens: list[str]) -> tuple[float, set[str]]:
        q_counts = Counter(query_tokens)
        d_counts = Counter(doc_tokens)
        matched = set(q_counts).intersection(d_counts)
        if not matched:
            return 0.0, matched

        total_docs = max(len(self.documents), 1)
        bm25_like = 0.0
        for term in matched:
            idf = math.log((total_docs + 1) / (self._doc_freq[term] + 0.5)) + 1
            bm25_like += idf * min(d_counts[term], 3)

        overlap = len(matched) / max(len(set(query_tokens)), 1)
        length_norm = 1 / math.sqrt(max(len(doc_tokens), 1))
        return (bm25_like * length_norm) + overlap, matched
