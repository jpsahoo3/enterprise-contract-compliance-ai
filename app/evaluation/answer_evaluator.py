# app/evaluation/answer_evaluator.py

from app.core.logger import get_logger

logger = get_logger()


class AnswerEvaluator:
    """
    Evaluates answer faithfulness and quality.
    """

    def evaluate_faithfulness(
        self,
        answer: str,
        retrieved_docs
    ):
        """
        Basic answer grounding score.
        """

        logger.info(
            "Evaluating answer faithfulness"
        )

        context = " ".join(
            [
                doc.page_content.lower()
                for doc in retrieved_docs
            ]
        )

        answer_words = answer.lower().split()

        matched = sum(
            1
            for word in answer_words
            if word in context
        )

        faithfulness_score = matched / max(
            len(answer_words),
            1
        )

        logger.info(
            f"Faithfulness score: {faithfulness_score}"
        )

        return faithfulness_score