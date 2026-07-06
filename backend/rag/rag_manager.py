"""
rag_manager.py

Main RAG Manager for ImpactAI.
"""

from rag.loader import DocumentLoader
from rag.splitter import DocumentSplitter
from rag.chroma_db import ChromaVectorDB
from rag.retriever import DocumentRetriever


class RAGManager:
    """
    Main interface for the entire RAG pipeline.
    """

    def __init__(self):

        self.loader = DocumentLoader()

        self.splitter = DocumentSplitter()

        self.vector_db = ChromaVectorDB()

        self.retriever = DocumentRetriever()

    # ==========================================================
    # Index Document
    # ==========================================================

    def index_document(self, file_path: str):
        """
        Load a document and store it inside ChromaDB.
        """

        print("=" * 60)
        print("Loading Document...")
        print("=" * 60)

        text = self.loader.load(file_path)

        print(f"Characters Loaded : {len(text)}")

        print("=" * 60)
        print("Splitting Document...")
        print("=" * 60)

        chunks = self.splitter.split(text)

        print(f"Chunks Created : {len(chunks)}")

        print("=" * 60)
        print("Saving to ChromaDB...")
        print("=" * 60)

        self.vector_db.add_documents(chunks)

        print("=" * 60)
        print("Document Indexed Successfully!")
        print("=" * 60)

    # ==========================================================
    # Search
    # ==========================================================

    def search(
        self,
        query: str,
        top_k: int = 5
    ) -> str:
        """
        Retrieve relevant context.
        """

        return self.retriever.retrieve_context(
            query=query,
            top_k=top_k
        )

    # ==========================================================
    # Statistics
    # ==========================================================

    def stats(self):
        """
        Return database statistics.
        """

        return {

            "documents": self.vector_db.count()

        }

    # ==========================================================
    # Reset Database
    # ==========================================================

    def clear_database(self):
        """
        Delete all indexed documents.
        """

        self.vector_db.clear()