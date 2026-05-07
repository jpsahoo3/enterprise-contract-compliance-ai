# app/reporting/executive_report.py

from app.prompts.prompt_templates import (
    executive_report_prompt
)

from app.core.logger import get_logger

logger = get_logger()


class ExecutiveReportGenerator:
    """
    Generates executive-level compliance summary reports.
    """

    def __init__(
        self,
        llm_manager
    ):
        self.llm_manager = llm_manager

    def generate_report(
        self,
        context: str
    ):
        """
        Generate executive report using LLM.
        """

        logger.info(
            "Generating executive risk report"
        )

        final_prompt = executive_report_prompt.format(
            context=context
        )

        report = self.llm_manager.generate_response(
            final_prompt
        )

        logger.info(
            "Executive report generated successfully"
        )

        return report