# app/chunking/parent_child_chunker.py

from langchain.text_splitter import RecursiveCharacterTextSplitter

from app.core.logger import get_logger

logger = get_logger()


class ParentChildChunker:
    """
    Parent-child chunking strategy.
    Small child chunks for retrieval,
    large parent chunks for final context.
    """

    def __init__(self):
        self.parent_splitter = RecursiveCharacterTextSplitter(
            chunk_size=2000,
            chunk_overlap=200
        )

        self.child_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

    def split_documents(self, documents):
        """
        Generate parent and child chunks.
        """

        logger.info(
            "Starting parent-child chunking"
        )

        parent_docs = self.parent_splitter.split_documents(
            documents
        )

        child_docs = []

        for parent in parent_docs:
            children = self.child_splitter.split_documents(
                [parent]
            )

            for child in children:
                child.metadata["parent_content"] = (
                    parent.page_content
                )

            child_docs.extend(children)

        logger.info(
            f"Parent chunks: {len(parent_docs)}, Child chunks: {len(child_docs)}"
        )

        return child_docs