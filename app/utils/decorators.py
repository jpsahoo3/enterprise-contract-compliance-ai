# app/utils/decorators.py

import time
from functools import wraps

from app.core.logger import get_logger

logger = get_logger()


def execution_timer(func):
    """
    Measure function execution time.
    Useful for embeddings, retrieval, LLM latency tracking.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        logger.info(
            f"{func.__name__} executed in {round(end - start, 2)} seconds"
        )

        return result

    return wrapper


def retry_on_failure(
    retries=3,
    delay=2
):
    """
    Retry decorator for unstable operations
    like model calls or vector DB loading.
    """

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):

            for attempt in range(1, retries + 1):
                try:
                    return func(*args, **kwargs)

                except Exception as e:
                    logger.warning(
                        f"Attempt {attempt} failed for {func.__name__}: {str(e)}"
                    )

                    if attempt == retries:
                        logger.exception(
                            f"Final failure after {retries} retries"
                        )
                        raise

                    time.sleep(delay)

        return wrapper

    return decorator