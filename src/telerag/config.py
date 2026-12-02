"""Runtime settings, overridable through environment variables."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path


def _env(name: str, default: str) -> str:
    return os.environ.get(name, default)


@dataclass(frozen=True)
class Settings:
    corpus_dir: Path = field(default_factory=lambda: Path(_env("TELERAG_CORPUS", "corpus")))
    cache_dir: Path = field(default_factory=lambda: Path(_env("TELERAG_CACHE", ".cache")))
    embed_model: str = field(default_factory=lambda: _env("TELERAG_EMBED_MODEL", "BAAI/bge-small-en-v1.5"))
    rerank_model: str = field(default_factory=lambda: _env("TELERAG_RERANK_MODEL", "Xenova/ms-marco-MiniLM-L-6-v2"))
    chunk_words: int = 100
    chunk_overlap: int = 25
    # Any OpenAI-compatible chat completions endpoint (Ollama, vLLM, LM Studio, OpenAI...)
    llm_base_url: str = field(default_factory=lambda: _env("LLM_BASE_URL", "http://localhost:11434/v1"))
    llm_model: str = field(default_factory=lambda: _env("LLM_MODEL", "llama3.2"))
    llm_api_key: str = field(default_factory=lambda: _env("LLM_API_KEY", "not-needed"))
    llm_timeout: float = 60.0
