# app/api/schemas.py

from pydantic import BaseModel


class AskRequest(BaseModel):
    """
    User query request model.
    """

    file_path: str
    question: str


class ReportRequest(BaseModel):
    """
    Executive report request model.
    """

    file_path: str


class ComplianceRequest(BaseModel):
    """
    Compliance check request model.
    """

    file_path: str


class StandardResponse(BaseModel):
    """
    Generic response model.
    """

    status: str
    message: str
    data: dict | None = None