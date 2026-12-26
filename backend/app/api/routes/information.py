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
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):

    service = InformationService(db)

    return service.get_documents(
        user=current_user,
        skip=skip,
        limit=limit
    )


# --------------------------------------------------
# SEARCH DOCUMENTS
# --------------------------------------------------

@router.get("/search")
def search_information(
    query: str = Query(..., min_length=1),
    category: Optional[str] = None,
    verification_status: Optional[str] = None,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):

    service = InformationService(db)

    return service.search_information(

        user=current_user,

        query=query,

        category=category,

        verification_status=verification_status

    )


# --------------------------------------------------
# ASK A QUESTION ABOUT DOCUMENTS
# --------------------------------------------------

@router.post("/ask")
def ask_information_question(
    question: str,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):

    if not question.strip():

        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    service = InformationService(db)

    return service.answer_question(

        user=current_user,

        question=question

    )


# --------------------------------------------------
# GET DOCUMENT DETAILS
# --------------------------------------------------

@router.get("/documents/{document_id}")
def get_document_details(
    document_id: str,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):

    service = InformationService(db)

    document = service.get_document_by_id(

        document_id=document_id,

        user=current_user

    )

    if not document:

        raise HTTPException(
            status_code=404,
            detail="Document not found or access denied."
        )

    return document


# --------------------------------------------------
# GET DOCUMENT VERSION HISTORY
# --------------------------------------------------

@router.get("/documents/{document_id}/versions")
def get_document_versions(
    document_id: str,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):

    service = InformationService(db)

    return service.get_document_versions(

        document_id=document_id,

        user=current_user

    )

# FACT LOOKUP - APPROVED DOCUMENTS

@router.get("/fact-lookup")
def fact_lookup_endpoint(
    query: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    service = FactLookupService(db)
    return service.lookup(query)
