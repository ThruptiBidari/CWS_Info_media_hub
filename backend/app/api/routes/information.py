
"""
CWS Media & Information Hub
File: information.py

Institutional information and document API routes.
"""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.dependencies import (
    get_db,
    get_current_active_user
)

from app.services.information_service import InformationService
from app.services.fact_lookup_service import FactLookupService


router = APIRouter(
    prefix="/information",
    tags=["Information"]
)


# --------------------------------------------------
# GET ALL DOCUMENTS
# --------------------------------------------------

@router.get("/documents")
def get_documents(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    service = InformationService(db)
    return service.get_documents()


# --------------------------------------------------
# SEARCH INFORMATION
# --------------------------------------------------

@router.get("/search")
def search_information(
    query: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    service = InformationService(db)
    return service.search_information(query)


# --------------------------------------------------
# ASK QUESTION
# --------------------------------------------------

@router.post("/ask")
def ask_question(
    question: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    service = InformationService(db)
    return service.answer_question(question)


# --------------------------------------------------
# GET DOCUMENT BY ID
# --------------------------------------------------

@router.get("/documents/{document_id}")
def get_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    service = InformationService(db)
    return service.get_document_by_id(document_id)


# --------------------------------------------------
# GET DOCUMENT VERSIONS
# --------------------------------------------------

@router.get("/documents/{document_id}/versions")
def get_document_versions(
    document_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    service = InformationService(db)
    return service.get_document_versions(document_id)


# --------------------------------------------------
# FACT LOOKUP - APPROVED DOCUMENTS
# --------------------------------------------------

@router.get("/fact-lookup")
def fact_lookup_endpoint(
    query: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    service = FactLookupService(db)
    return service.lookup(query)
