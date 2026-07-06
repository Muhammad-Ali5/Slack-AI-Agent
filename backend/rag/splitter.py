"""
splitter.py

Splits documents into smaller chunks for RAG.
"""

from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentSplitter:
    """
    Splits long text into smaller chunks.
    """

    def __init__(

        self,

        chunk_size: int = 1000,

        chunk_overlap: int = 200,

    ):

        self.splitter = RecursiveCharacterTextSplitter(

            chunk_size=chunk_size,

            chunk_overlap=chunk_overlap,

            length_function=len,

            separators=[

                "\n\n",

                "\n",

                ". ",

                " ",

                ""

            ]

        )

    # ==========================================================
    # Split Text
    # ==========================================================

    def split(self, text: str) -> list[str]:
        """
        Split text into chunks.
        """

        return self.splitter.split_text(text)

    # ==========================================================
    # Chunk Statistics
    # ==========================================================

    def chunk_info(self, chunks: list[str]) -> dict:
        """
        Return information about generated chunks.
        """

        return {

            "total_chunks": len(chunks),

            "average_chunk_size": (

                sum(len(chunk) for chunk in chunks)

                // max(len(chunks), 1)

            ),

            "largest_chunk": (

                max((len(chunk) for chunk in chunks), default=0)

            ),

            "smallest_chunk": (

                min((len(chunk) for chunk in chunks), default=0)

            )

        }


TextSplitter = DocumentSplitter