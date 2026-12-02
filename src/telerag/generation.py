"""Prompt construction and an OpenAI-compatible chat client with graceful degradation."""

from __future__ import annotations

import logging

import httpx

from .chunking import Chunk

log = logging.getLogger(__name__)

SYSTEM_PROMPT = (
    "You are a telecommunications engineering assistant.\n"
    "Rules:\n"
    "1. Answer the question in one to three complete sentences, using ONLY facts from the numbered context passages.\n"
    "2. After each sentence, cite the passage(s) it comes from, e.g. [1] or [1][3].\n"
    "3. If the passages do not contain the answer, reply exactly: I don't know."
)


def build_messages(question: str, chunks: list[Chunk]) -> list[dict[str, str]]:
    context = "\n\n".join(f"[{i}] ({c.title} > {c.section})\n{c.text}" for i, c in enumerate(chunks, start=1))
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
    ]


def extractive_fallback(hits) -> str:
    """Used when no LLM is reachable: return the best passage verbatim with its citation."""
    if not hits:
        return "No relevant passages found."
    chunk = hits[0][0]
    return f"(No LLM available - most relevant passage) {chunk.text} [1]"


class LLMClient:
    def __init__(self, base_url: str, model: str, api_key: str, timeout: float = 60.0,
                 transport: httpx.BaseTransport | None = None) -> None:
        self.model = model
        self.client = httpx.Client(
            base_url=base_url.rstrip("/"),
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=timeout,
            transport=transport,
        )

    def chat(self, messages: list[dict[str, str]], temperature: float = 0.0) -> str | None:
        """Return the completion text, or ``None`` if the backend is unavailable."""
        try:
            r = self.client.post("/chat/completions",
                                 json={"model": self.model, "messages": messages, "temperature": temperature})
            r.raise_for_status()
            return r.json()["choices"][0]["message"]["content"].strip()
        except (httpx.HTTPError, KeyError, IndexError, ValueError) as exc:
            log.warning("LLM backend unavailable (%s); falling back to extractive answer", exc)
            return None
