
from app.repositories.document_repository import DocumentRepository
from fact_lookup import fact_lookup


class FactLookupService:

    def __init__(self, db):
        self.repository = DocumentRepository(db)

    def lookup(self, query):
        documents = self.repository.get_verified_documents()

        document_data = []

        for doc in documents:
            if not doc.extracted_text:
                continue

            document_data.append({
                "content": doc.extracted_text,
                "source": doc.title or doc.filename or "Untitled document",
                "is_verified": doc.is_verified,
                "verification_status": doc.verification_status
            })

        return fact_lookup(query, document_data)
