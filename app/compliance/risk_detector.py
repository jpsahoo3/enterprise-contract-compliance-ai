# app/compliance/risk_detector.py

from app.core.constants import RISK_KEYWORDS
from app.core.logger import get_logger

logger = get_logger()


class RiskDetector:
    """
    Detects risky clauses using keyword heuristics.
    LLM deep analysis will be added later as second layer.
    """

    def __init__(self):
        self.risk_keywords = RISK_KEYWORDS

    def detect_risks(
        self,
        documents
    ):
        """
        Identify risky clauses from document chunks.
        """

        logger.info(
            "Starting risk detection"
        )

        detected_risks = []

        for doc in documents:
            content = doc.page_content.lower()

            for keyword in self.risk_keywords:
                if keyword.lower() in content:
                    detected_risks.append({
                        "risk_keyword": keyword,
                        "source": doc.metadata.get(
                            "source_file",
                            "Unknown"
                        ),
                        "page": doc.metadata.get(
                            "page",
                            "N/A"
                        ),
                        "snippet": doc.page_content[:500]
                    })

        logger.info(
            f"Detected {len(detected_risks)} risk clauses"
        )

        return detected_risks