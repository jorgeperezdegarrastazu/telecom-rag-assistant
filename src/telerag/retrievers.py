"""Sparse (BM25), dense (bi-encoder) and hybrid (RRF) retrievers plus a cross-encoder reranker."""

from __future__ import annotations

import hashlib
import math
import re
from collections import Counter
from pathlib import Path

import numpy as np

from .chunking import Chunk

Hit = tuple[Chunk, float]

_TOKEN = re.compile(r"[a-z0-9]+(?:[./-][a-z0-9]+)*")
STOPWORDS = frozenset(
    """a an and are as at be because been but by can do does for from has have how i if in into is it its
    more most no not of on one or so such than that the their them then there these they this to too two
    use used uses was we what when where which while who why will with would you your""".split()
)


def tokenize(text: str) -> list[str]:
    tokens = [t for t in _TOKEN.findall(text.lower()) if t not in STOPWORDS]
    # Very light normalisation of plurals so "codes" matches "code" (but keep "less", "ss" etc.)
    return [t[:-1] if len(t) > 3 and t.endswith("s") and not t.endswith("ss") else t for t in tokens]


class BM25Retriever:
    """Okapi BM25 implemented from scratch on top of numpy."""

    def __init__(self, chunks: list[Chunk], k1: float = 1.5, b: float = 0.75) -> None:
        self.chunks, self.k1, self.b = chunks, k1, b
        docs = [tokenize(c.contextual_text) for c in chunks]
        self.doc_len = np.array([len(d) for d in docs], dtype=float)
        self.avgdl = self.doc_len.mean()
        self.tf = [Counter(d) for d in docs]
        df = Counter(t for d in docs for t in set(d))
        n = len(docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def scores(self, query: str) -> np.ndarray:
        s = np.zeros(len(self.chunks))
        norm = self.k1 * (1 - self.b + self.b * self.doc_len / self.avgdl)
        for term in set(tokenize(query)):
            idf = self.idf.get(term)
            if idf is None:
                continue
            tf = np.array([d.get(term, 0) for d in self.tf], dtype=float)
            s += idf * tf * (self.k1 + 1) / (tf + norm)
        return s

    def search(self, query: str, k: int = 5) -> list[Hit]:
        s = self.scores(query)
        top = np.argsort(-s)[:k]
        return [(self.chunks[i], float(s[i])) for i in top]


class DenseRetriever:
    """Bi-encoder retrieval with cosine similarity. Embeddings are cached on disk."""

    def __init__(self, chunks: list[Chunk], model_name: str, cache_dir: Path | None = None) -> None:
        from fastembed import TextEmbedding  # imported lazily: heavy dependency

        self.chunks = chunks
        self.model = TextEmbedding(model_name=model_name)
        texts = [c.contextual_text for c in chunks]
        digest = hashlib.sha1(("\n".join(texts) + model_name).encode()).hexdigest()[:12]
        cache = Path(cache_dir) / f"emb_{digest}.npy" if cache_dir else None
        if cache and cache.exists():
            self.emb = np.load(cache)
        else:
            self.emb = self._normalize(np.array(list(self.model.passage_embed(texts))))
            if cache:
                cache.parent.mkdir(parents=True, exist_ok=True)
                np.save(cache, self.emb)

    @staticmethod
    def _normalize(x: np.ndarray) -> np.ndarray:
        return x / np.linalg.norm(x, axis=-1, keepdims=True)

    def search(self, query: str, k: int = 5) -> list[Hit]:
        q = self._normalize(np.array(list(self.model.query_embed([query])))[0])
        s = self.emb @ q
        top = np.argsort(-s)[:k]
        return [(self.chunks[i], float(s[i])) for i in top]


def reciprocal_rank_fusion(rankings: list[list[Hit]], k: int = 60, top_k: int = 5) -> list[Hit]:
    """Combine several rankings with RRF: score(d) = sum over rankings of 1 / (k + rank(d)).

    RRF only uses ranks, so it needs no calibration between BM25 scores and cosine similarities.
    """
    scores: dict[str, float] = {}
    by_id: dict[str, Chunk] = {}
    for ranking in rankings:
        for rank, (chunk, _) in enumerate(ranking, start=1):
            scores[chunk.id] = scores.get(chunk.id, 0.0) + 1.0 / (k + rank)
            by_id[chunk.id] = chunk
    ordered = sorted(scores, key=scores.get, reverse=True)[:top_k]
    return [(by_id[i], scores[i]) for i in ordered]


class CrossEncoderReranker:
    """Re-scores (query, passage) pairs jointly; slower but more precise than a bi-encoder."""

    def __init__(self, model_name: str) -> None:
        from fastembed.rerank.cross_encoder import TextCrossEncoder

        self.model = TextCrossEncoder(model_name=model_name)

    def rerank(self, query: str, hits: list[Hit], k: int = 5) -> list[Hit]:
        scores = list(self.model.rerank(query, [c.contextual_text for c, _ in hits]))
        order = np.argsort(-np.array(scores))[:k]
        return [(hits[i][0], float(scores[i])) for i in order]
