# app/evaluation/rag_evaluator.py

from app.core.logger import get_logger

logger = get_logger()


class RAGEvaluator:
    """
    Evaluates retrieval quality.
    """

    def calculate_retrieval_precision(
        self,
        retrieved_docs,
        expected_keywords
    ):
        """
        Simple retrieval precision check.
        """

        logger.info(
            "Evaluating retrieval precision"
        )

        matched = 0
        total = len(expected_keywords)

        combined_text = " ".join(
            [
                doc.page_content.lower()
                for doc in retrieved_docs
            ]
        )

        for keyword in expected_keywords:
            if keyword.lower() in combined_text:
                matched += 1

        precision = matched / max(total, 1)

        logger.info(
            f"Retrieval precision: {precision}"
        )

        return precision