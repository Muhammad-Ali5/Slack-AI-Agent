"""
retriever.py

Retrieves relevant document chunks from ChromaDB.
"""

from rag.chroma_db import ChromaVectorDB


class DocumentRetriever:
    """
    Retrieves the most relevant chunks
    for a user query.
    """

    def __init__(self):

        self.vector_db = ChromaVectorDB()

    # ==========================================================
    # Retrieve Documents
    # ==========================================================

    def retrieve(
        self,
        query: str,
        top_k: int = 5
    ) -> list[str]:
        """
        Retrieve top matching document chunks.
        """

        results = self.vector_db.search(
            query=query,
            top_k=top_k
        )

        documents = results.get("documents", [])

        if not documents:
            return []

        return documents[0]

    # ==========================================================
    # Retrieve Context
    # ==========================================================

    def retrieve_context(
        self,
        query: str,
        top_k: int = 5
    ) -> str:
        """
        Return retrieved chunks as one string.
        """

        documents = self.retrieve(
            query=query,
            top_k=top_k
        )

        if not documents:
            return ""

        return "\n\n".join(documents)