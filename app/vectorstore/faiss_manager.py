# app/vectorstore/faiss_manager.py

import os

from langchain_community.vectorstores import FAISS

from app.core.config import get_settings
from app.core.logger import get_logger

logger = get_logger()
settings = get_settings()


class FAISSManager:
    """
    Handles FAISS vector store operations.
    """

    def __init__(self, embedding_model):
        self.embedding_model = embedding_model
        self.db_path = settings.VECTOR_DB_PATH

    def create_vector_store(self, documents):
        """
        Create FAISS vector store from documents.
        """

        logger.info(
            "Creating FAISS vector store"
        )

        vector_store = FAISS.from_documents(
            documents,
            self.embedding_model
        )

        logger.info(
            "FAISS vector store created successfully"
        )

        return vector_store

    def save_vector_store(self, vector_store):
        """
        Save vector DB locally.
        """

        logger.info(
            f"Saving vector store to: {self.db_path}"
        )

        if not os.path.exists(self.db_path):
            os.makedirs(self.db_path)

        vector_store.save_local(self.db_path)

        logger.info(
            "Vector store saved successfully"
        )

    def load_vector_store(self):
        """
        Load existing FAISS vector DB.
        """

        logger.info(
            "Loading existing vector store"
        )

        vector_store = FAISS.load_local(
            self.db_path,
            self.embedding_model,
            allow_dangerous_deserialization=True
        )

        logger.info(
            "Vector store loaded successfully"
        )

        return vector_store