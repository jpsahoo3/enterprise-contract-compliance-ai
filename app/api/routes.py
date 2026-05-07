# app/api/routes.py

from fastapi import APIRouter, UploadFile, File

from app.api.schemas import (
    AskRequest,
    ReportRequest,
    ComplianceRequest
)

from app.workflow.langgraph_flow import ContractWorkflow
from app.compliance.risk_detector import RiskDetector
from app.compliance.compliance_checker import ComplianceChecker
from app.reporting.executive_report import ExecutiveReportGenerator
from app.llm.llm_manager import LLMManager

router = APIRouter()

workflow = ContractWorkflow()
risk_detector = RiskDetector()
compliance_checker = ComplianceChecker()
llm_manager = LLMManager()
report_generator = ExecutiveReportGenerator(
    llm_manager
)


@router.get("/health")
def health_check():
    """
    Health check endpoint.
    """

    return {
        "status": "success",
        "message": "Service is running"
    }


@router.post("/ask")
def ask_question(
    request: AskRequest
):
    """
    Grounded document Q&A endpoint.
    """

    graph = workflow.build_graph()

    result = graph.invoke({
        "file_path": request.file_path,
        "query": request.question
    })

    return {
        "status": "success",
        "message": "Answer generated",
        "data": {
            "response": result["final_response"]
        }
    }


@router.post("/report")
def generate_report(
    request: ReportRequest
):
    """
    Executive report endpoint.
    """

    graph = workflow.build_graph()

    result = graph.invoke({
        "file_path": request.file_path,
        "query": "Generate executive report"
    })

    report = report_generator.generate_report(
        result["final_response"]
    )

    return {
        "status": "success",
        "message": "Executive report generated",
        "data": {
            "report": report
        }
    }


@router.post("/compliance-check")
def compliance_check(
    request: ComplianceRequest
):
    """
    Risk detection + compliance gap analysis.
    """

    graph = workflow.build_graph()

    result = graph.invoke({
        "file_path": request.file_path,
        "query": "Analyze compliance risks"
    })

    retrieved_docs = result["retrieved_docs"]

    risks = risk_detector.detect_risks(
        retrieved_docs
    )

    combined_text = " ".join(
        [
            doc.page_content
            for doc in retrieved_docs
        ]
    )

    missing_sections = (
        compliance_checker.check_missing_sections(
            combined_text
        )
    )

    return {
        "status": "success",
        "message": "Compliance analysis completed",
        "data": {
            "detected_risks": risks,
            "missing_sections": missing_sections
        }
    }