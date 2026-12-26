"""
Dashboard Service

Provides aggregated information for the CWS dashboard.
"""

from sqlalchemy.orm import Session

from app.repositories.media_repository import MediaRepository
from app.repositories.document_repository import DocumentRepository
from app.repositories.collection_repository import CollectionRepository


class DashboardService:

    def __init__(self, db: Session):

        self.media_repository = MediaRepository(db)

        self.document_repository = DocumentRepository(db)

        self.collection_repository = CollectionRepository(db)

    def get_dashboard_statistics(self):

        return {
            "total_media": self.media_repository.count(),

            "total_documents": self.document_repository.count(),

            "total_collections": self.collection_repository.count(),
        }

    def get_recent_media(self, limit: int = 8):

        return self.media_repository.get_recent(limit)

    def get_recent_documents(self, limit: int = 5):

        return self.document_repository.get_recent(limit)

    def get_dashboard_data(self):

        statistics = self.get_dashboard_statistics()

        recent_media = self.get_recent_media()

        recent_documents = self.get_recent_documents()

        return {
            "statistics": statistics,

            "recent_media": recent_media,

            "recent_documents": recent_documents,
        }