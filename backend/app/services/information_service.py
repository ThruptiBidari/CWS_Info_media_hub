"""
Information Service

Handles indexed institutional information and documents.
"""

from typing import Dict, Any

from sqlalchemy.orm import Session

from app.repositories.document_repository import DocumentRepository


class InformationService:

    def __init__(self, db: Session):

        self.repository = DocumentRepository(db)

    def create_document(
        self,
        document_data: Dict[str, Any],
    ):

        document_data = dict(document_data)

        document_data.setdefault("is_verified", False)
        document_data.setdefault("verification_status", "pending")

        return self.repository.create(document_data)

    def get_document(self, document_id: int):

        document = self.repository.get_by_id(document_id)

        if not document:
            raise ValueError("Document not found.")

        return document

    def get_document_by_drive_id(self, drive_file_id: str):

        return self.repository.get_by_drive_id(drive_file_id)

    def get_all_documents(
        self,
        page: int = 1,
        page_size: int = 20,
    ):

        skip = (page - 1) * page_size

        return self.repository.get_all(
            skip=skip,
            limit=page_size,
        )

    def search_documents(self, filters: Dict[str, Any]):

        query = filters.get("query")

        if query:
            return self.repository.search_extracted_text(query)

        category = filters.get("category")

        if category:
            return self.repository.get_by_category(category)

        return self.get_all_documents()

    def get_verified_documents(self):

        return self.repository.get_verified_documents()

    def update_document(
        self,
        document_id: int,
        update_data: Dict[str, Any],
    ):

        document = self.repository.update(
            document_id,
            update_data,
        )

        if not document:
            raise ValueError("Document not found.")

        return document

    def delete_document(self, document_id: int):

        deleted = self.repository.delete(document_id)

        if not deleted:
            raise ValueError("Document not found.")

        return {
            "message": "Document index record deleted successfully."
        }

    def get_recent_documents(self, limit: int = 10):

        return self.repository.get_recent(limit)

    def get_document_count(self):

        return self.repository.count()