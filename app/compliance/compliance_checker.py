# app/compliance/compliance_checker.py

from app.core.constants import MANDATORY_COMPLIANCE_SECTIONS
from app.core.logger import get_logger

logger = get_logger()


class ComplianceChecker:
    """
    Detects missing mandatory compliance sections.
    """

    def __init__(self):
        self.required_sections = (
            MANDATORY_COMPLIANCE_SECTIONS
        )

    def check_missing_sections(
        self,
        full_text: str
    ):
        """
        Identify missing compliance sections.
        """

        logger.info(
            "Starting compliance gap analysis"
        )

        text_lower = full_text.lower()

        missing_sections = []

        for section in self.required_sections:
            if section.lower() not in text_lower:
                missing_sections.append(section)

        logger.info(
            f"Missing sections found: {len(missing_sections)}"
        )

        return missing_sections