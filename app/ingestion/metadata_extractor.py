# app/ingestion/metadata_extractor.py

from datetime import datetime


class MetadataExtractor:
    """
    Adds metadata to documents for traceability.
    """

    def enrich_metadata(
        self,
        documents,
        source_file: str
    ):
        """
        Add standard metadata fields.
        """

        for doc in documents:
            doc.metadata["source_file"] = source_file
            doc.metadata["processed_at"] = str(
                datetime.utcnow()
            )

            if "page" not in doc.metadata:
                doc.metadata["page"] = "N/A"

        return documents