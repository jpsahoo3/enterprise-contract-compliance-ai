# app/embeddings/embedding_model.py

# from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
from app.core.config import get_settings
from app.core.exceptions import EmbeddingGenerationError
from app.core.logger import get_logger

logger = get_logger()
settings = get_settings()


class EmbeddingManager:
    """
    Handles embedding generation using BGE embeddings.
    """

    def __init__(self):
        try:
            logger.info(
                f"Loading embedding model: {settings.EMBEDDING_MODEL}"
            )

            self.embedding_model = HuggingFaceEmbeddings(
                model_name=settings.EMBEDDING_MODEL,
                model_kwargs={"device": "cpu"},
                encode_kwargs={
                    "normalize_embeddings": True
                }
            )

            logger.info(
                "Embedding model loaded successfully"
            )

        except Exception as e:
            logger.exception(
                f"Embedding model initialization failed: {str(e)}"
            )
            raise EmbeddingGenerationError(str(e))

    def get_embedding_model(self):
        """
        Return initialized embedding model.
        """

        return self.embedding_model