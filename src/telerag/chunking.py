"""Markdown-aware chunking.

Documents are split on second-level headings first, so a chunk never mixes two
sections, and long sections are then cut into overlapping, sentence-aligned windows.
Each chunk keeps its document title and section as metadata, which is also prepended
to the text that gets embedded ("contextual chunk headers").
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")


@dataclass(frozen=True)
class Chunk:
    id: str
    doc: str
    title: str
    section: str
    text: str

    @property
    def contextual_text(self) -> str:
        return f"{self.title} - {self.section}: {self.text}"


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def parse_markdown(text: str) -> tuple[str, list[tuple[str, str]]]:
    """Return the document title and a list of (section heading, section body)."""
    title, sections, current, body = "", [], None, []
    for line in text.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("## "):
            if current is not None:
                sections.append((current, " ".join(body).strip()))
            current, body = line[3:].strip(), []
        elif line.strip():
            body.append(line.strip())
    if current is not None:
        sections.append((current, " ".join(body).strip()))
    return title, sections


def split_sentences_into_windows(text: str, max_words: int, overlap: int) -> list[str]:
    """Greedy sentence packing into windows of at most ``max_words`` words, with
    roughly ``overlap`` words of trailing context repeated at the start of the next window."""
    sentences = [s for s in _SENTENCE_END.split(text) if s]
    windows, current = [], []
    for sentence in sentences:
        n_current = sum(len(s.split()) for s in current)
        if current and n_current + len(sentence.split()) > max_words:
            windows.append(" ".join(current))
            carry, n = [], 0
            for s in reversed(current):
                n += len(s.split())
                if n > overlap:
                    break
                carry.insert(0, s)
            current = carry
        current.append(sentence)
    if current:
        windows.append(" ".join(current))
    return windows


def chunk_document(path: Path, max_words: int = 100, overlap: int = 25) -> list[Chunk]:
    doc = path.stem
    title, sections = parse_markdown(path.read_text(encoding="utf-8"))
    chunks = []
    for section, body in sections:
        for i, window in enumerate(split_sentences_into_windows(body, max_words, overlap)):
            chunks.append(Chunk(f"{doc}#{slugify(section)}-{i}", doc, title, section, window))
    return chunks


def load_corpus(corpus_dir: Path, max_words: int = 100, overlap: int = 25) -> list[Chunk]:
    files = sorted(Path(corpus_dir).glob("*.md"))
    if not files:
        raise FileNotFoundError(f"No markdown files found in {corpus_dir}")
    return [c for f in files for c in chunk_document(f, max_words, overlap)]
