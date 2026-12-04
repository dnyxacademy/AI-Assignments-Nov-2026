from functools import lru_cache
from pathlib import Path
from typing import Any

import chromadb
from chromadb.utils.embedding_functions import ONNXMiniLM_L6_V2

from .config import settings


@lru_cache(maxsize=1)
def get_collection():
    path = Path(settings.chroma_path)

    if not path.exists():
        raise RuntimeError(
            f"Chroma database not found at {path}."
        )

    client = chromadb.PersistentClient(path=str(path))

    try:
        return client.get_collection(settings.collection_name)
    except Exception as exc:
        raise RuntimeError(
            f"Chroma collection '{settings.collection_name}' is missing."
        ) from exc


@lru_cache(maxsize=1)
def get_embedding_model():
    return ONNXMiniLM_L6_V2()


def lookup_documents(query: str, top_k: int = 5) -> dict[str, Any]:
    if not query or len(query.strip()) < 3:
        raise ValueError("Search query must contain at least 3 characters.")

    if not 1 <= top_k <= 8:
        raise ValueError("top_k must be between 1 and 8.")

    collection = get_collection()
    count = collection.count()

    if count == 0:
        return {"hits": [], "message": "The agriculture collection is empty."}

    k = min(top_k, count)

    vector = get_embedding_model()([query])[0].tolist()

    result = collection.query(
        query_embeddings=[vector],
        n_results=k,
        include=["documents", "metadatas", "distances"],
    )

    hits = []

    for doc, meta, distance in zip(
        result["documents"][0],
        result["metadatas"][0],
        result["distances"][0],
    ):
        hits.append({
            "text": doc,
            "source": str(meta.get("filename", "unknown")),
            "chunk": int(meta.get("chunk_number", meta.get("chunk", -1))),
            "distance": float(distance),
        })

    return {"hits": hits, "message": "ok"}
