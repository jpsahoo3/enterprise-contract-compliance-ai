# app/chunking/recursive_chunker.py

from langchain.text_splitter import RecursiveCharacterTextSplitter

from app.core.config import get_settings
from app.core.logger import get_logger

logger = get_logger()
settings = get_settings()


class RecursiveChunker:
    """
    Recursive chunking for baseline legal document splitting.
    """

    def __init__(self):
        self.chunk_size = settings.MAX_CHUNK_SIZE
        self.chunk_overlap = settings.CHUNK_OVERLAP

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ]
        )

    def split_documents(self, documents):
        """
        Split documents into recursive chunks.
        """

        logger.info(
            "Starting recursive chunking process"
        )

        chunks = self.splitter.split_documents(documents)

        logger.info(
            f"Recursive chunking completed: {len(chunks)} chunks created"
        )

        return chunks