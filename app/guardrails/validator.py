# app/guardrails/validator.py

from app.guardrails.grounding import GroundingValidator
from app.guardrails.injection_filter import PromptInjectionFilter


class ResponseValidator:
    """
    Final response validation pipeline.
    """

    def __init__(self):
        self.injection_filter = PromptInjectionFilter()
        self.grounding_validator = GroundingValidator()

    def validate(
        self,
        query: str,
        response: str,
        retrieved_docs
    ):
        """
        Validate final response safety.
        """

        if not self.injection_filter.is_safe_query(query):
            return (
                False,
                "Unsafe query detected. Request rejected."
            )

        if not self.grounding_validator.validate_grounding(
            response,
            retrieved_docs
        ):
            return (
                False,
                "The uploaded documents do not contain sufficient information."
            )

        return (
            True,
            response
        )