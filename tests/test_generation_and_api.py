import httpx
from fastapi.testclient import TestClient

from telerag.api import create_app
from telerag.config import Settings
from telerag.generation import LLMClient, build_messages
from telerag.pipeline import RAGPipeline

from .conftest import ROOT


def _fake_llm(request: httpx.Request) -> httpx.Response:
    body = request.read().decode()
    assert "Context:" in body and "[1]" in body
    return httpx.Response(200, json={"choices": [{"message": {"content": "Use RTS/CTS [1]."}}]})


def _pipeline(transport=None) -> RAGPipeline:
    pipe = RAGPipeline(Settings(corpus_dir=ROOT / "corpus", llm_base_url="http://llm.invalid/v1"))
    pipe.llm = LLMClient("http://llm.invalid/v1", "test-model", "key", timeout=2, transport=transport)
    return pipe


def test_prompt_numbers_every_passage(chunks):
    messages = build_messages("q?", chunks[:3])
    assert messages[0]["role"] == "system"
    assert all(f"[{i}]" in messages[1]["content"] for i in (1, 2, 3))


def test_ask_uses_llm_when_available():
    result = _pipeline(httpx.MockTransport(_fake_llm)).ask("How to avoid hidden node collisions?", mode="bm25")
    assert result.llm_used and result.answer == "Use RTS/CTS [1]."


def test_ask_falls_back_to_extractive_answer_when_llm_is_down():
    def down(request):
        raise httpx.ConnectError("connection refused")

    result = _pipeline(httpx.MockTransport(down)).ask("How to avoid hidden node collisions?", mode="bm25")
    assert not result.llm_used
    assert "RTS" in result.answer


def test_api_endpoints():
    with TestClient(create_app(_pipeline(httpx.MockTransport(_fake_llm)))) as client:
        assert client.get("/health").json()["status"] == "ok"

        r = client.get("/search", params={"q": "MPLS label size", "k": 3, "mode": "bm25"})
        assert r.status_code == 200 and len(r.json()) == 3
        assert r.json()[0]["title"] == "MPLS and Provider VPNs"

        r = client.post("/ask", json={"question": "What is OpenFlow?", "mode": "bm25"})
        assert r.status_code == 200 and r.json()["llm_used"] is True

        assert client.post("/ask", json={"question": "hi", "mode": "bm25"}).status_code == 422
        assert client.get("/search", params={"q": "x y", "mode": "magic"}).status_code == 422
