# app/retrieval/retriever.py

from app.core.config import get_settings
from app.core.exceptions import RetrievalError
from app.core.logger import get_logger

logger = get_logger()
settings = get_settings()


class ContractRetriever:
    """
    Handles retrieval of relevant legal clauses.
    """

    def __init__(self, vector_store):
        self.vector_store = vector_store
        self.top_k = settings.TOP_K_RETRIEVAL

    def retrieve_documents(self, query: str):
        """
        Retrieve top relevant chunks for a user query.
        """

        try:
            logger.info(
                f"Starting retrieval for query: {query}"
            )

            results = self.vector_store.similarity_search(
                query,
                k=self.top_k
            )

            logger.info(
                f"Retrieved {len(results)} relevant chunks"
            )

            if not results:
                raise RetrievalError(
                    "No relevant documents found"
                )

            return results

        except Exception as e:
            logger.exception(
                f"Retrieval failed: {str(e)}"
            )
            raise RetrievalError(str(e))