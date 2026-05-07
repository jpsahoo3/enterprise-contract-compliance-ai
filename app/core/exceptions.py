# app/core/exceptions.py


class DocumentProcessingError(Exception):
    """
    Raised when document parsing fails.
    """
    pass


class EmbeddingGenerationError(Exception):
    """
    Raised when embeddings fail.
    """
    pass


class RetrievalError(Exception):
    """
    Raised when retrieval pipeline fails.
    """
    pass


class GuardrailValidationError(Exception):
    """
    Raised when unsafe response detected.
    """
    pass