from telerag.chunking import Chunk, parse_markdown, split_sentences_into_windows
from telerag.evaluate import load_qa

from .conftest import ROOT


def test_parse_markdown_sections():
    title, sections = parse_markdown("# Title\n\n## A\nfirst line\nsecond line\n\n## B\nbody b\n")
    assert title == "Title"
    assert sections == [("A", "first line second line"), ("B", "body b")]


def test_windows_respect_limit_and_overlap():
    text = " ".join(f"Sentence number {i} has six words." for i in range(30))
    windows = split_sentences_into_windows(text, max_words=30, overlap=10)
    assert len(windows) > 1
    assert all(len(w.split()) <= 30 for w in windows)
    # the last sentence of a window is repeated at the start of the next one
    assert windows[1].startswith(windows[0].split(". ")[-1].rstrip("."))


def test_corpus_chunks_are_unique_and_non_empty(chunks: list[Chunk]):
    assert len(chunks) > 40
    assert len({c.id for c in chunks}) == len(chunks)
    assert all(c.text and c.section and c.title for c in chunks)


def test_every_gold_label_exists_in_corpus(chunks: list[Chunk]):
    sections = {(c.doc, c.section) for c in chunks}
    for path in sorted((ROOT / "eval").glob("*.jsonl")):
        for item in load_qa(path):
            assert (item["doc"], item["section"]) in sections, item["id"]
