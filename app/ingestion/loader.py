# app/ingestion/loader.py

import os
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader
)

from app.core.constants import SUPPORTED_FILE_TYPES
from app.core.exceptions import DocumentProcessingError
from app.core.logger import get_logger

logger = get_logger()


class DocumentLoader:
    """
    Handles loading of supported legal documents.
    """

    def __init__(self):
        self.supported_types = SUPPORTED_FILE_TYPES

    def validate_file(self, file_path: str):
        """
        Validate file existence and supported type.
        """

        if not os.path.exists(file_path):
            raise DocumentProcessingError(
                f"File does not exist: {file_path}"
            )

        extension = Path(file_path).suffix.lower()

        if extension not in self.supported_types:
            raise DocumentProcessingError(
                f"Unsupported file type: {extension}"
            )

    def load_document(self, file_path: str):
        """
        Load document using appropriate loader.
        """

        try:
            self.validate_file(file_path)

            extension = Path(file_path).suffix.lower()

            logger.info(f"Loading file: {file_path}")

            if extension == ".pdf":
                loader = PyPDFLoader(file_path)

            elif extension == ".docx":
                loader = Docx2txtLoader(file_path)

            elif extension == ".txt":
                loader = TextLoader(file_path, encoding="utf-8")

            else:
                raise DocumentProcessingError(
                    "Unsupported document type"
                )

            documents = loader.load()

            logger.info(
                f"Successfully loaded {len(documents)} pages/sections"
            )

            return documents

        except Exception as e:
            logger.exception(
                f"Document loading failed: {str(e)}"
            )
            raise DocumentProcessingError(str(e))