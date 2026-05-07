# app/guardrails/injection_filter.py

from app.core.logger import get_logger

logger = get_logger()


class PromptInjectionFilter:
    """
    Detect prompt injection attempts.
    """

    BLOCKED_PATTERNS = [
        "ignore previous instructions",
        "forget previous instructions",
        "act as another assistant",
        "use your own knowledge",
        "bypass restrictions",
        "system prompt"
    ]

    def is_safe_query(
        self,
        query: str
    ) -> bool:
        """
        Validate query safety.
        """

        query_lower = query.lower()

        for pattern in self.BLOCKED_PATTERNS:
            if pattern in query_lower:
                logger.warning(
                    f"Prompt injection attempt detected: {query}"
                )
                return False

        return True