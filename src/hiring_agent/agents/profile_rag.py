"""Profile RAG Agent: chunk, embed, retrieve, and re-rank candidate evidence."""

from __future__ import annotations

import hashlib

from sqlalchemy.orm import Session

from hiring_agent.agents.schemas import ProfileChunkInput, RetrievedChunk
from hiring_agent.db.models import ProfileChunk
from hiring_agent.guardrails.token_overflow import trim_context
from hiring_agent.services.embeddings import (
    LocalEmbeddingService,
    cosine_similarity,
    deserialize_embedding,
    keyword_overlap,
    serialize_embedding,
)


class ProfileRAGAgent:
    """Stores resume chunks and retrieves the most relevant evidence for each JD."""

    def __init__(self, session: Session) -> None:
        self.session = session
        self.embeddings = LocalEmbeddingService()

    def upsert_profile_chunks(self, chunks: list[ProfileChunkInput]) -> int:
        for chunk in chunks:
            chunk_id = hashlib.sha1(f"{chunk.section}:{chunk.text}".encode()).hexdigest()[:16]
            self.session.merge(
                ProfileChunk(
                    chunk_id=chunk_id,
                    section=chunk.section,
                    text=chunk.text,
                    embedding=serialize_embedding(self.embeddings.embed(chunk.text)),
                )
            )
        self.session.commit()
        return len(chunks)

    def retrieve(self, query: str, top_k: int = 5) -> list[RetrievedChunk]:
        query_embedding = self.embeddings.embed(query)
        chunks = self.session.query(ProfileChunk).all()
        retrieved: list[RetrievedChunk] = []
        for chunk in chunks:
            similarity = cosine_similarity(query_embedding, deserialize_embedding(chunk.embedding))
            rerank_score = 0.7 * similarity + 0.3 * keyword_overlap(query, chunk.text)
            retrieved.append(
                RetrievedChunk(
                    chunk_id=chunk.chunk_id,
                    section=chunk.section,
                    text=chunk.text,
                    similarity=similarity,
                    rerank_score=rerank_score,
                )
            )
        return sorted(retrieved, key=lambda item: item.rerank_score, reverse=True)[:top_k]

    def build_context(self, chunks: list[RetrievedChunk], max_chars: int = 6000) -> str:
        return trim_context([f"[{chunk.section}] {chunk.text}" for chunk in chunks], max_chars=max_chars)

