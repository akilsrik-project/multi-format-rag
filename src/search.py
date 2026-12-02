import json
import re
from pathlib import Path

import chromadb
from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder, SentenceTransformer

BASE = Path(__file__).parent.parent
CHUNKS_FOLDER = BASE / "data" / "chunks"

embedder = SentenceTransformer("all-MiniLM-L6-v2")
reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def load_chunks():
    chunks = []
    for f in sorted(CHUNKS_FOLDER.glob("*.json")):
        chunks.extend(json.loads(f.read_text(encoding="utf-8")))
    for i, c in enumerate(chunks):
        c["id"] = str(i)
    return chunks


def tokenize(text):
    # keeps codes like "hr-204" as one token
    return re.findall(r"[a-z0-9\-]+", text.lower())


CHUNKS = load_chunks()

# BM25 index
bm25 = BM25Okapi([tokenize(c["text"]) for c in CHUNKS])

# Vector index (in memory, rebuilt on each run)
client = chromadb.EphemeralClient()
collection = client.get_or_create_collection("chunks", metadata={"hnsw:space": "cosine"})
collection.add(
    ids=[c["id"] for c in CHUNKS],
    documents=[c["text"] for c in CHUNKS],
    embeddings=embedder.encode([c["text"] for c in CHUNKS]).tolist(),
)


def bm25_search(query, k=20):
    scores = bm25.get_scores(tokenize(query))
    ranked = sorted(range(len(CHUNKS)), key=lambda i: scores[i], reverse=True)[:k]
    return [CHUNKS[i] for i in ranked]


def vector_search(query, k=20):
    emb = embedder.encode([query]).tolist()
    res = collection.query(query_embeddings=emb, n_results=min(k, len(CHUNKS)))
    return [CHUNKS[int(i)] for i in res["ids"][0]]


def hybrid_search(query, k=20, rrf_k=60):
    # Reciprocal Rank Fusion: sum of 1 / (rrf_k + rank) across both lists
    scores = {}
    for results in (bm25_search(query, k), vector_search(query, k)):
        for rank, c in enumerate(results, start=1):
            scores[c["id"]] = scores.get(c["id"], 0) + 1 / (rrf_k + rank)
    best = sorted(scores, key=scores.get, reverse=True)[:k]
    return [CHUNKS[int(i)] for i in best]


def hybrid_rerank(query, candidates=20, top=5):
    # retrieve top 20 with hybrid, rerank with cross-encoder, keep top 5
    cands = hybrid_search(query, k=candidates)
    scores = reranker.predict([(query, c["text"]) for c in cands])
    order = sorted(range(len(cands)), key=lambda i: scores[i], reverse=True)[:top]
    return [cands[i] for i in order]


if __name__ == "__main__":
    q = "What is the leave policy?"
    methods = [
        ("BM25", bm25_search),
        ("Vector", vector_search),
        ("Hybrid", hybrid_search),
        ("Hybrid + rerank", hybrid_rerank),
    ]
    for name, fn in methods:
        print("\n==", name)
        for c in fn(q)[:3]:
            print("-", c["source"], "|", c["page_or_section"], "|", c["text"][:60].replace("\n", " "))
