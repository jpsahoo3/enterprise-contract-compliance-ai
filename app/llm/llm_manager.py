# app/llm/llm_manager.py

import concurrent.futures

from langchain_community.llms import Ollama

from app.core.config import settings
from app.core.logger import get_logger

logger = get_logger()


class LLMManager:
    """
    Enterprise LLM manager with:
    - timeout handling
    - fallback model support
    - production-safe inference
    """

    def __init__(self):

        # ============================================
        # PRIMARY MODEL
        # ============================================

        self.primary_llm = Ollama(
            base_url=settings.OLLAMA_BASE_URL,
            model=settings.PRIMARY_MODEL,
            temperature=0
        )

        # ============================================
        # FALLBACK MODEL
        # ============================================

        self.fallback_llm = Ollama(
            base_url=settings.OLLAMA_BASE_URL,
            model=settings.FALLBACK_MODEL,
            temperature=0
        )

    # =====================================================
    # INTERNAL INVOCATION
    # =====================================================

    def _invoke_llm(
        self,
        llm,
        prompt
    ):
        """
        Internal helper for model invocation.
        """

        return llm.invoke(
            prompt
        )

    # =====================================================
    # MAIN RESPONSE GENERATION
    # =====================================================

    def generate_response(
        self,
        prompt,
        timeout=120
    ):
        """
        Generate grounded enterprise response.
        Includes:
        - timeout protection
        - fallback model handling
        """

        logger.info(
            "Generating LLM response using primary model"
        )

        try:

            with concurrent.futures.ThreadPoolExecutor() as executor:

                future = executor.submit(
                    self._invoke_llm,
                    self.primary_llm,
                    prompt
                )

                response = future.result(
                    timeout=timeout
                )

            logger.info(
                "Primary model response generated successfully"
            )

            return response

        # =====================================================
        # TIMEOUT HANDLING
        # =====================================================

        except concurrent.futures.TimeoutError:

            logger.error(
                "Primary model timed out"
            )

            return (
                "The request timed out while generating the response. "
                "Please try again with a smaller document or simpler query."
            )

        # =====================================================
        # FALLBACK MODEL
        # =====================================================

        except Exception as primary_error:

            logger.warning(
                f"Primary model failed: {str(primary_error)}"
            )

            logger.info(
                "Switching to fallback model"
            )

            try:

                response = self.fallback_llm.invoke(
                    prompt
                )

                logger.info(
                    "Fallback model generated response successfully"
                )

                return response

            except Exception as fallback_error:

                logger.exception(
                    f"Fallback model also failed: {str(fallback_error)}"
                )

                return (
                    "An unexpected error occurred during response generation."
                )