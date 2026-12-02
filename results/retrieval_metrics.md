### qa

Retrieval results on 55 questions

| Retriever | Recall@1 | Recall@3 | Recall@5 | MRR@10 | Latency (ms) |
|---|---|---|---|---|---|
| bm25 | 0.927 | 0.982 | 0.982 | 0.958 | 0.4 |
| dense | 0.727 | 0.964 | 0.982 | 0.842 | 25.6 |
| hybrid | 0.891 | 1.000 | 1.000 | 0.942 | 28.9 |
| hybrid_rerank | 0.927 | 1.000 | 1.000 | 0.964 | 939.7 |

### qa_paraphrase

Retrieval results on 25 questions

| Retriever | Recall@1 | Recall@3 | Recall@5 | MRR@10 | Latency (ms) |
|---|---|---|---|---|---|
| bm25 | 0.440 | 0.720 | 0.800 | 0.592 | 0.1 |
| dense | 0.520 | 0.680 | 0.960 | 0.653 | 16.9 |
| hybrid | 0.520 | 0.800 | 0.880 | 0.682 | 18.6 |
| hybrid_rerank | 0.680 | 0.920 | 0.920 | 0.807 | 956.8 |
