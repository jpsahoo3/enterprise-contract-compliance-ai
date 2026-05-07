# app/utils/helpers.py

import os


def ensure_directory_exists(
    path: str
):
    """
    Create directory if missing.
    """

    if not os.path.exists(path):
        os.makedirs(path)


def combine_document_text(
    documents
):
    """
    Combine multiple document chunks into one text block.
    Useful for compliance checking and reporting.
    """

    return " ".join(
        [
            doc.page_content
            for doc in documents
        ]
    )


def safe_metadata(
    doc,
    key,
    default="N/A"
):
    """
    Safe metadata access helper.
    """

    return doc.metadata.get(
        key,
        default
    )