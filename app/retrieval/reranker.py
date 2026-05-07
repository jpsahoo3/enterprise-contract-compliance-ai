# app/retrieval/reranker.py

from rapidfuzz import fuzz

from app.core.logger import get_logger

logger = get_logger()


class SimpleReranker:
    """
    Lightweight reranker using fuzzy matching.
    Improves relevance ordering before LLM call.
    """

    def rerank(
        self,
        query: str,
        documents
    ):
        """
        Re-rank retrieved documents by relevance score.
        """

        logger.info(
            "Starting reranking process"
        )

        scored_docs = []

        for doc in documents:
            score = fuzz.partial_ratio(
                query.lower(),
                doc.page_content.lower()
            )

            scored_docs.append(
                (score, doc)
            )

        scored_docs.sort(
            key=lambda x: x[0],
            reverse=True
        )

        reranked_docs = [
            doc for score, doc in scored_docs
        ]

        logger.info(
            "Reranking completed"
        )

        return reranked_docs