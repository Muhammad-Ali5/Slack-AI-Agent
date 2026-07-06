"""
embedding.py

Provides a lightweight embedding implementation used by the RAG pipeline.
"""

import hashlib
import math
import re


class EmbeddingVector(list):
    """Simple vector wrapper with a tolist() helper."""

    def tolist(self):
        return list(self)


class EmbeddingResult(list):
    """Container for multiple embedding vectors with a tolist() helper."""

    def tolist(self):
        return [item.tolist() if hasattr(item, "tolist") else list(item) for item in self]


class EmbeddingModel:
    """Deterministic embedding model for local development and testing."""

    def __init__(self, dimensions: int = 32):
        self.dimensions = dimensions

    def _tokenize(self, text: str) -> list[str]:
        return [token.lower() for token in re.split(r"\W+", text) if token]

    def _embed_text(self, text: str) -> EmbeddingVector:
        tokens = self._tokenize(text)
        vector = [0.0] * self.dimensions

        if not tokens:
            return EmbeddingVector(vector)

        for index, token in enumerate(tokens):
            digest = hashlib.sha256(token.encode("utf-8")).digest()
            value = sum(digest) / 255.0
            vector[index % self.dimensions] += value / len(tokens)

        magnitude = math.sqrt(sum(value * value for value in vector))
        if magnitude:
            vector = [value / magnitude for value in vector]

        return EmbeddingVector(vector)

    def embed_text(self, text: str) -> EmbeddingVector:
        return self._embed_text(text)

    def embed_documents(self, documents: list[str]) -> EmbeddingResult:
        return EmbeddingResult([self._embed_text(document) for document in documents])


EmbeddingProvider = EmbeddingModel