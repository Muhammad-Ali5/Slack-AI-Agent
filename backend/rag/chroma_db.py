"""
chroma_db.py

Handles all interaction with ChromaDB.
"""

import uuid
import chromadb
from rag.embedding import EmbeddingModel


class ChromaVectorDB:
    """
    ChromaDB Vector Store
    """

    def __init__(self):

        # Persistent Database
        self.client = chromadb.PersistentClient(
            path="database/chroma_db"
        )

        self.collection = self.client.get_or_create_collection(
            name="impact_ai_documents"
        )

        self.embedding_model = EmbeddingModel()

    # ==========================================================
    # Add Documents
    # ==========================================================

    def add_documents(
        self,
        documents: list[str]
    ):

        embeddings = self.embedding_model.embed_documents(
            documents
        )


        ids = [str(uuid.uuid4()) for _ in documents]

        self.collection.add(

            ids=ids,

            documents=documents,

            embeddings=embeddings.tolist()

        )

    # ==========================================================
    # Search Similar Documents
    # ==========================================================

    def search(
        self,
        query: str,
        top_k: int = 5
    ):

        query_embedding = self.embedding_model.embed_text(
            query
        )

        results = self.collection.query(

            query_embeddings=[query_embedding.tolist()],

            n_results=top_k

        )

        return results

    # ==========================================================
    # Count Documents
    # ==========================================================

    def count(self):

        return self.collection.count()

    # ==========================================================
    # Delete Collection
    # ==========================================================

    def clear(self):

        self.client.delete_collection(
            "impact_ai_documents"
        )

        self.collection = self.client.get_or_create_collection(
            "impact_ai_documents"
        )