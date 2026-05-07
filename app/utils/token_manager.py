# app/utils/token_manager.py

import tiktoken

from app.core.logger import get_logger

logger = get_logger()


class TokenManager:
    """
    Handles token counting and context trimming.
    """

    def __init__(
        self,
        model_name="gpt-4"
    ):
        self.encoding = tiktoken.get_encoding(
            "cl100k_base"
        )

    def count_tokens(
        self,
        text: str
    ) -> int:
        """
        Count tokens in text.
        """

        return len(
            self.encoding.encode(text)
        )

    def trim_context(
        self,
        documents,
        max_tokens=4000
    ):
        """
        Trim retrieved context to fit token budget.
        """

        logger.info(
            "Starting token-aware context trimming"
        )

        total_tokens = 0

        selected_docs = []

        for doc in documents:

            doc_tokens = self.count_tokens(
                doc.page_content
            )

            if total_tokens + doc_tokens > max_tokens:
                break

            selected_docs.append(doc)

            total_tokens += doc_tokens

        logger.info(
            f"Final context token count: {total_tokens}"
        )

        return selected_docs