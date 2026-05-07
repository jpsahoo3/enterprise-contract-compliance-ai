# app/chunking/semantic_chunker.py

from sentence_transformers import SentenceTransformer

from app.core.config import get_settings
from app.core.logger import get_logger

logger = get_logger()
settings = get_settings()


class SemanticChunker:
    """
    Lightweight semantic chunking strategy.
    Groups semantically related paragraphs.
    """

    def __init__(self):
        self.embedding_model = SentenceTransformer(
            settings.EMBEDDING_MODEL
        )

    def split_by_paragraph(self, text: str):
        """
        Split raw text by paragraphs.
        """

        paragraphs = [
            p.strip()
            for p in text.split("\n")
            if p.strip()
        ]

        return paragraphs

    def split_documents(self, text: str):
        """
        Semantic-style chunking approximation.
        """

        logger.info(
            "Starting semantic chunking"
        )

        paragraphs = self.split_by_paragraph(text)

        # simplified semantic grouping
        chunks = []

        current_chunk = ""

        for para in paragraphs:
            if len(current_chunk) + len(para) < 1000:
                current_chunk += " " + para
            else:
                chunks.append(current_chunk.strip())
                current_chunk = para

        if current_chunk:
            chunks.append(current_chunk.strip())

        logger.info(
            f"Semantic chunking completed: {len(chunks)} chunks created"
        )

        return chunks