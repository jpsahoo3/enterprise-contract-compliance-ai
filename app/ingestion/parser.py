# app/ingction/parser.py

import re

from app.core.logger import get_logger

logger = get_logger()


class DocumentParser:
    """
    Cleans and normalizes document text.
    """

    def clean_text(self, text: str) -> str:
        """
        Normalize extracted text.
        """

        logger.info("Starting text cleaning process")

        # remove multiple spaces
        text = re.sub(r"\s+", " ", text)

        # remove repeated newlines
        text = re.sub(r"\n+", "\n", text)

        # remove unwanted symbols if needed
        text = re.sub(r"[^\w\s\.,;:()\-/]", "", text)

        cleaned_text = text.strip()

        logger.info("Text cleaning completed")

        return cleaned_text