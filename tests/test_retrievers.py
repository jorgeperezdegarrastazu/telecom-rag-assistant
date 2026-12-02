import pytest

from telerag.chunking import Chunk
from telerag.retrievers import BM25Retriever, reciprocal_rank_fusion, tokenize


def _chunk(i: int, text: str) -> Chunk:
    return Chunk(id=f"d#{i}", doc="d", title="T", section=f"S{i}", text=text)


def test_tokenize_drops_stopwords_and_keeps_technical_terms():
    assert tokenize("What is the 802.11ax standard?") == ["802.11ax", "standard"]
    assert tokenize("codes") == ["code"]


def test_bm25_ranks_matching_document_first():
    chunks = [_chunk(0, "OFDMA divides the channel into subcarriers"),
              _chunk(1, "MPLS forwards packets using labels"),
              _chunk(2, "Labels are distributed with LDP")]
    hits = BM25Retriever(chunks).search("label switching", k=3)
    assert hits[0][0].id in {"d#1", "d#2"}
    assert hits[-1][0].id == "d#0"


def test_bm25_finds_the_right_section_in_the_corpus(chunks):
    hit = BM25Retriever(chunks).search("hidden node RTS CTS", k=1)[0][0]
    assert hit.doc == "wifi" and hit.section == "Hidden node problem"


def test_rrf_rewards_agreement_between_rankings():
    a, b, c = _chunk(0, "a"), _chunk(1, "b"), _chunk(2, "c")
    fused = reciprocal_rank_fusion([[(a, 9.0), (b, 5.0)], [(b, 0.9), (c, 0.8)]], k=60, top_k=3)
    assert [h[0].id for h in fused] == ["d#1", "d#0", "d#2"]
    assert fused[0][1] == pytest.approx(1 / 62 + 1 / 61)


@pytest.mark.models
def test_dense_retrieval_handles_paraphrases(chunks, tmp_path):
    from telerag.retrievers import DenseRetriever

    dense = DenseRetriever(chunks, "BAAI/bge-small-en-v1.5", tmp_path)
    top = [c.doc for c, _ in dense.search("Why do echoes from buildings blur consecutive symbols?", k=3)]
    assert "multipath-fading" in top
