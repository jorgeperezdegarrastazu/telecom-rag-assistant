"""Command-line interface.

    telerag search "what is the hidden node problem?" --mode bm25
    telerag ask "why does the LTE uplink use SC-FDMA?"
    telerag eval --out results/
    telerag serve --port 8000
"""

from __future__ import annotations

import argparse
import json
import textwrap
from pathlib import Path

from .pipeline import MODES, RAGPipeline


def main() -> None:
    parser = argparse.ArgumentParser(prog="telerag", description="Telecom RAG assistant")
    sub = parser.add_subparsers(dest="command", required=True)

    for name in ("search", "ask"):
        p = sub.add_parser(name)
        p.add_argument("query")
        p.add_argument("-k", type=int, default=4)
        p.add_argument("--mode", choices=MODES, default="hybrid_rerank")

    p = sub.add_parser("eval", help="evaluate every retrieval strategy on the labelled question sets")
    p.add_argument("--qa", type=Path, nargs="+", default=[Path("eval/qa.jsonl"), Path("eval/qa_paraphrase.jsonl")])
    p.add_argument("--out", type=Path, default=Path("results"))

    p = sub.add_parser("serve", help="start the REST API")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8000)

    args = parser.parse_args()

    if args.command == "serve":
        import uvicorn

        uvicorn.run("telerag.api:app", host=args.host, port=args.port)
        return

    pipeline = RAGPipeline()
    if args.command == "search":
        for rank, (chunk, score) in enumerate(pipeline.retrieve(args.query, args.k, args.mode), start=1):
            print(f"{rank}. [{score:.3f}] {chunk.title} > {chunk.section}")
            print(textwrap.indent(textwrap.fill(chunk.text, 100), "   "), end="\n\n")
    elif args.command == "ask":
        result = pipeline.ask(args.query, args.k, args.mode)
        print(textwrap.fill(result.answer, 100), "\n\nSources:")
        for i, (chunk, _) in enumerate(result.sources, start=1):
            print(f"  [{i}] {chunk.title} > {chunk.section}")
    elif args.command == "eval":
        from .evaluate import evaluate, load_qa, plot, to_markdown

        args.out.mkdir(parents=True, exist_ok=True)
        reports, tables = {}, []
        for qa_path in args.qa:
            qa = load_qa(qa_path)
            reports[qa_path.stem] = report = evaluate(pipeline, qa)
            tables.append(f"### {qa_path.stem}\n\n" + to_markdown(report, len(qa)))
            plot(report, args.out / f"retrieval_{qa_path.stem}.png")
        (args.out / "retrieval_metrics.json").write_text(json.dumps(reports, indent=2))
        (args.out / "retrieval_metrics.md").write_text("\n".join(tables))
        print("\n".join(tables))


if __name__ == "__main__":
    main()
