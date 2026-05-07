# app/guardrails/grounding.py

from app.core.logger import get_logger

logger = get_logger()


class GroundingValidator:
    """
    Basic grounding validation.
    Ensures response relates to retrieved content.
    """

    def validate_grounding(
        self,
        response: str,
        retrieved_docs
    ) -> bool:
        """
        Validate response against retrieved documents.
        """

        combined_context = " ".join(
            [
                doc.page_content.lower()
                for doc in retrieved_docs
            ]
        )

        response_lower = response.lower()

        matched_terms = 0

        for word in response_lower.split():
            if word in combined_context:
                matched_terms += 1

        grounding_score = matched_terms / max(
            len(response_lower.split()),
            1
        )

        logger.info(
            f"Grounding score: {grounding_score}"
        )

        return grounding_score > 0.25