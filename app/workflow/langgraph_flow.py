# app/workflow/langgraph_flow.py

from typing import TypedDict

from langgraph.graph import StateGraph, END

from app.ingestion.loader import DocumentLoader
from app.ingestion.parser import DocumentParser
from app.ingestion.metadata_extractor import MetadataExtractor

from app.chunking.parent_child_chunker import ParentChildChunker

from app.embeddings.embedding_model import EmbeddingManager
from app.vectorstore.faiss_manager import FAISSManager

from app.retrieval.retriever import ContractRetriever
from app.retrieval.reranker import SimpleReranker

from app.llm.llm_manager import LLMManager

from app.guardrails.validator import ResponseValidator

from app.prompts.prompt_templates import qa_prompt

from app.utils.token_manager import TokenManager

from app.core.logger import get_logger

logger = get_logger()


class ContractState(TypedDict):
    """
    Shared workflow state across LangGraph nodes.
    """

    file_path: str
    query: str

    documents: list
    chunks: list

    retrieved_docs: list

    response: str
    final_response: str


class ContractWorkflow:
    """
    Enterprise Contract RAG Workflow using LangGraph.
    """

    def __init__(self):

        # =========================
        # Ingestion Layer
        # =========================
        self.loader = DocumentLoader()

        self.parser = DocumentParser()

        self.metadata = MetadataExtractor()

        # =========================
        # Chunking Layer
        # =========================
        self.chunker = ParentChildChunker()

        # =========================
        # Embedding Layer
        # =========================
        self.embedding_manager = EmbeddingManager()

        self.embedding_model = (
            self.embedding_manager.get_embedding_model()
        )

        # =========================
        # Vector Store
        # =========================
        self.faiss_manager = FAISSManager(
            self.embedding_model
        )

        # =========================
        # Retrieval Layer
        # =========================
        self.reranker = SimpleReranker()

        # =========================
        # Token Manager
        # =========================
        self.token_manager = TokenManager()

        # =========================
        # LLM Layer
        # =========================
        self.llm_manager = LLMManager()

        # =========================
        # Guardrails
        # =========================
        self.validator = ResponseValidator()

    # =========================================================
    # NODE 1 — LOAD DOCUMENTS
    # =========================================================

    def load_documents_node(
        self,
        state: ContractState
    ):
        """
        Load uploaded legal documents.
        """

        logger.info(
            "Starting document loading node"
        )

        documents = self.loader.load_document(
            state["file_path"]
        )

        # enrich metadata
        documents = self.metadata.enrich_metadata(
            documents,
            state["file_path"]
        )

        # optional parsing cleanup
        for doc in documents:
            doc.page_content = (
                self.parser.clean_text(
                    doc.page_content
                )
            )

        logger.info(
            f"Loaded {len(documents)} documents/pages"
        )

        return {
            "documents": documents
        }

    # =========================================================
    # NODE 2 — CHUNK DOCUMENTS
    # =========================================================

    def chunk_documents_node(
        self,
        state: ContractState
    ):
        """
        Create parent-child chunks.
        """

        logger.info(
            "Starting chunking node"
        )

        chunks = self.chunker.split_documents(
            state["documents"]
        )

        logger.info(
            f"Generated {len(chunks)} chunks"
        )

        return {
            "chunks": chunks
        }

    # =========================================================
    # NODE 3 — CREATE VECTOR STORE
    # =========================================================

    def create_vector_store_node(
        self,
        state: ContractState
    ):
        """
        Generate embeddings and create FAISS vector DB.
        """

        logger.info(
            "Starting vector store creation node"
        )

        vector_store = (
            self.faiss_manager.create_vector_store(
                state["chunks"]
            )
        )

        self.faiss_manager.save_vector_store(
            vector_store
        )

        logger.info(
            "Vector store created and saved"
        )

        return state

    # =========================================================
    # NODE 4 — RETRIEVE CONTEXT
    # =========================================================

    def retrieve_context_node(
        self,
        state: ContractState
    ):
        """
        Retrieve relevant legal clauses.
        """

        logger.info(
            "Starting retrieval node"
        )

        vector_store = (
            self.faiss_manager.load_vector_store()
        )

        retriever = ContractRetriever(
            vector_store
        )

        docs = retriever.retrieve_documents(
            state["query"]
        )

        # rerank retrieved docs
        reranked_docs = self.reranker.rerank(
            state["query"],
            docs
        )

        logger.info(
            f"Retrieved and reranked {len(reranked_docs)} chunks"
        )

        return {
            "retrieved_docs": reranked_docs
        }

    # =========================================================
    # NODE 5 — GENERATE ANSWER
    # =========================================================

    def generate_answer_node(
        self,
        state: ContractState
    ):
        """
        Generate grounded answer using retrieved context.
        Includes token-aware context trimming.
        """

        logger.info(
            "Starting answer generation node"
        )

        # ============================================
        # TOKEN-AWARE CONTEXT MANAGEMENT
        # ============================================

        trimmed_docs = (
            self.token_manager.trim_context(
                state["retrieved_docs"],
                max_tokens=4000
            )
        )

        # ============================================
        # BUILD CONTEXT
        # ============================================

        context = "\n\n".join(
            [
                doc.page_content
                for doc in trimmed_docs
            ]
        )

        logger.info(
            "Context successfully prepared"
        )

        # ============================================
        # BUILD PROMPT
        # ============================================

        final_prompt = qa_prompt.format(
            context=context,
            question=state["query"]
        )

        logger.info(
            "Prompt successfully generated"
        )

        # ============================================
        # LLM RESPONSE
        # ============================================

        response = (
            self.llm_manager.generate_response(
                final_prompt
            )
        )

        logger.info(
            "LLM response generated successfully"
        )

        return {
            "response": response
        }

    # =========================================================
    # NODE 6 — VALIDATE RESPONSE
    # =========================================================

    def validate_response_node(
        self,
        state: ContractState
    ):
        """
        Validate final response using guardrails.
        """

        logger.info(
            "Starting response validation node"
        )

        is_valid, final_response = (
            self.validator.validate(
                state["query"],
                state["response"],
                state["retrieved_docs"]
            )
        )

        logger.info(
            f"Validation status: {is_valid}"
        )

        return {
            "final_response": final_response
        }

    # =========================================================
    # BUILD LANGGRAPH WORKFLOW
    # =========================================================

    def build_graph(self):
        """
        Build enterprise LangGraph workflow.
        """

        logger.info(
            "Building LangGraph workflow"
        )

        workflow = StateGraph(
            ContractState
        )

        # ============================================
        # REGISTER NODES
        # ============================================

        workflow.add_node(
            "load_documents",
            self.load_documents_node
        )

        workflow.add_node(
            "chunk_documents",
            self.chunk_documents_node
        )

        workflow.add_node(
            "create_vector_store",
            self.create_vector_store_node
        )

        workflow.add_node(
            "retrieve_context",
            self.retrieve_context_node
        )

        workflow.add_node(
            "generate_answer",
            self.generate_answer_node
        )

        workflow.add_node(
            "validate_response",
            self.validate_response_node
        )

        # ============================================
        # ENTRY POINT
        # ============================================

        workflow.set_entry_point(
            "load_documents"
        )

        # ============================================
        # WORKFLOW EDGES
        # ============================================

        workflow.add_edge(
            "load_documents",
            "chunk_documents"
        )

        workflow.add_edge(
            "chunk_documents",
            "create_vector_store"
        )

        workflow.add_edge(
            "create_vector_store",
            "retrieve_context"
        )

        workflow.add_edge(
            "retrieve_context",
            "generate_answer"
        )

        workflow.add_edge(
            "generate_answer",
            "validate_response"
        )

        workflow.add_edge(
            "validate_response",
            END
        )

        logger.info(
            "LangGraph workflow compiled successfully"
        )

        return workflow.compile()