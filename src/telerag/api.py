"""REST API (FastAPI). Run with: uvicorn telerag.api:app --reload"""

from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI, Query, Request
from pydantic import BaseModel, Field

from . import __version__
from .pipeline import MODES, Mode, RAGPipeline


class Source(BaseModel):
    id: str
    title: str
    section: str
    score: float
    text: str


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1000)
    k: int = Field(4, ge=1, le=10)
    mode: Mode = "hybrid_rerank"


class AskResponse(BaseModel):
    answer: str
    llm_used: bool
    sources: list[Source]


def _sources(hits) -> list[Source]:
    return [Source(id=c.id, title=c.title, section=c.section, score=s, text=c.text) for c, s in hits]


def create_app(pipeline: RAGPipeline | None = None) -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        app.state.pipeline = pipeline or RAGPipeline()
        yield

    app = FastAPI(title="Telecom RAG Assistant", version=__version__, lifespan=lifespan)

    @app.get("/health")
    def health(request: Request) -> dict:
        return {"status": "ok", "chunks": len(request.app.state.pipeline.chunks), "modes": list(MODES)}

    @app.get("/search", response_model=list[Source])
    def search(request: Request, q: str = Query(min_length=2), k: int = Query(5, ge=1, le=20),
               mode: Mode = "hybrid_rerank") -> list[Source]:
        return _sources(request.app.state.pipeline.retrieve(q, k, mode))

    @app.post("/ask", response_model=AskResponse)
    def ask(request: Request, body: AskRequest) -> AskResponse:
        result = request.app.state.pipeline.ask(body.question, body.k, body.mode)
        return AskResponse(answer=result.answer, llm_used=result.llm_used, sources=_sources(result.sources))

    return app


app = create_app()
