"""
loader.py

Loads documents for the RAG pipeline.
"""

from pathlib import Path
from pypdf import PdfReader


class DocumentLoader:
    """
    Responsible for loading documents.
    """

    # ==========================================================
    # Load PDF
    # ==========================================================

    def load_pdf(self, file_path: str) -> str:
        """
        Load a PDF file and return all extracted text.
        """

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    # ==========================================================
    # Load TXT
    # ==========================================================

    def load_text(self, file_path: str) -> str:
        """
        Load a plain text file.
        """

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        return path.read_text(
            encoding="utf-8"
        )

    # ==========================================================
    # Auto Loader
    # ==========================================================

    def load(self, file_path: str) -> str:
        """
        Automatically detect the file type.
        """

        suffix = Path(file_path).suffix.lower()

        if suffix == ".pdf":
            return self.load_pdf(file_path)

        elif suffix == ".txt":
            return self.load_text(file_path)

        raise ValueError(
            f"Unsupported file type: {suffix}"
        )