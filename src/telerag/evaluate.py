"""Offline retrieval evaluation against a labelled question set.

A retrieved chunk is relevant when it belongs to the gold (document, section) of the
question. Reported metrics: Recall@k (hit rate), MRR@10 and mean query latency.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np

from .pipeline import MODES, RAGPipeline

KS = (1, 3, 5)


def load_qa(path: Path) -> list[dict]:
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def first_relevant_rank(hits, doc: str, section: str) -> int | None:
    for rank, (chunk, _) in enumerate(hits, start=1):
        if chunk.doc == doc and chunk.section == section:
            return rank
    return None


def evaluate(pipeline: RAGPipeline, qa: list[dict], modes=MODES, depth: int = 10) -> dict:
    report = {}
    for mode in modes:
        pipeline.retrieve(qa[0]["question"], depth, mode)  # warm-up (model loading)
        ranks, latencies, misses = [], [], []
        for item in qa:
            t0 = time.perf_counter()
            hits = pipeline.retrieve(item["question"], depth, mode)
            latencies.append(time.perf_counter() - t0)
            rank = first_relevant_rank(hits, item["doc"], item["section"])
            ranks.append(rank)
            if rank != 1:
                misses.append({"id": item["id"], "question": item["question"], "rank": rank,
                               "gold": f"{item['doc']} > {item['section']}", "top1": hits[0][0].id})
        r = np.array([x if x is not None else np.inf for x in ranks])
        report[mode] = {
            **{f"recall@{k}": float(np.mean(r <= k)) for k in KS},
            "mrr@10": float(np.mean(np.where(np.isfinite(r), 1 / r, 0.0))),
            "latency_ms": float(1000 * np.mean(latencies)),
            "misses": misses,
        }
    return report


def to_markdown(report: dict, n_questions: int) -> str:
    lines = [f"Retrieval results on {n_questions} questions\n",
             "| Retriever | Recall@1 | Recall@3 | Recall@5 | MRR@10 | Latency (ms) |",
             "|---|---|---|---|---|---|"]
    for mode, m in report.items():
        lines.append(f"| {mode} | {m['recall@1']:.3f} | {m['recall@3']:.3f} | {m['recall@5']:.3f} "
                     f"| {m['mrr@10']:.3f} | {m['latency_ms']:.1f} |")
    return "\n".join(lines) + "\n"


def plot(report: dict, path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    metrics = ["recall@1", "recall@3", "recall@5", "mrr@10"]
    x = np.arange(len(metrics))
    width = 0.8 / len(report)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for i, (mode, m) in enumerate(report.items()):
        bars = ax.bar(x + i * width - 0.4 + width / 2, [m[k] for k in metrics], width, label=mode)
        ax.bar_label(bars, fmt="%.2f", fontsize=7, padding=1)
    ax.set_xticks(x, [k.replace("recall", "Recall").replace("mrr", "MRR") for k in metrics])
    ax.set_ylim(0, 1.18)
    ax.set_ylabel("Score")
    ax.set_title("Retrieval quality by strategy")
    ax.legend(loc="upper center", ncol=len(report), fontsize=8, frameon=False)
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
