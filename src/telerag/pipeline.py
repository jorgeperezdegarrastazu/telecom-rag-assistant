"""The RAG pipeline: retrieval (several strategies) + grounded answer generation."""

from __future__ import annotations

from dataclasses import dataclass
from functools import cached_property
from typing import Literal

from .chunking import Chunk, load_corpus
from .config import Settings
from .generation import LLMClient, build_messages, extractive_fallback
from .retrievers import BM25Retriever, CrossEncoderReranker, DenseRetriever, Hit, reciprocal_rank_fusion

Mode = Literal["bm25", "dense", "hybrid", "hybrid_rerank"]
MODES: tuple[Mode, ...] = ("bm25", "dense", "hybrid", "hybrid_rerank")


@dataclass
class Answer:
    answer: str
    sources: list[Hit]
    llm_used: bool


class RAGPipeline:
    """Heavy models (embeddings, reranker) are loaded lazily, the first time a mode needs them."""

    def __init__(self, settings: Settings | None = None, chunks: list[Chunk] | None = None) -> None:
        self.settings = settings or Settings()
        s = self.settings
        self.chunks = chunks if chunks is not None else load_corpus(s.corpus_dir, s.chunk_words, s.chunk_overlap)
        self.bm25 = BM25Retriever(self.chunks)
        self.llm = LLMClient(s.llm_base_url, s.llm_model, s.llm_api_key, s.llm_timeout)

    @cached_property
    def dense(self) -> DenseRetriever:
        return DenseRetriever(self.chunks, self.settings.embed_model, self.settings.cache_dir)

    @cached_property
    def reranker(self) -> CrossEncoderReranker:
        return CrossEncoderReranker(self.settings.rerank_model)

    def retrieve(self, query: str, k: int = 5, mode: Mode = "hybrid_rerank", candidates: int = 20) -> list[Hit]:
        if mode == "bm25":
            return self.bm25.search(query, k)
        if mode == "dense":
            return self.dense.search(query, k)
        fused = reciprocal_rank_fusion(
            [self.bm25.search(query, candidates), self.dense.search(query, candidates)], top_k=candidates
        )
        if mode == "hybrid":
            return fused[:k]
        if mode == "hybrid_rerank":
            return self.reranker.rerank(query, fused, k)
        raise ValueError(f"Unknown mode '{mode}'. Available: {MODES}")

    def ask(self, question: str, k: int = 4, mode: Mode = "hybrid_rerank") -> Answer:
        hits = self.retrieve(question, k, mode)
        text = self.llm.chat(build_messages(question, [c for c, _ in hits]))
        if text is None:
            return Answer(extractive_fallback(hits), hits, llm_used=False)
        return Answer(text, hits, llm_used=True)
