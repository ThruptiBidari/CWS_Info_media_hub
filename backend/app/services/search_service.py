"""
Search Service

Coordinates different search methods and combines
their results into a unified search response.
"""

from typing import Dict, Any, List

from sqlalchemy.orm import Session

from app.repositories.media_repository import MediaRepository
from app.repositories.document_repository import DocumentRepository

from app.search.keyword_search import KeywordSearch
from app.search.document_search import DocumentSearch
from app.search.metadata_search import MetadataSearch
from app.search.ranking import SearchRanking


class SearchService:

    def __init__(self, db: Session):

        self.media_repository = MediaRepository(db)

        self.document_repository = DocumentRepository(db)

        self.keyword_search = KeywordSearch()

        self.document_search = DocumentSearch()

        self.metadata_search = MetadataSearch()

        self.ranking = SearchRanking()

    def search(
        self,
        query: str,
        search_type: str = "all",
        filters: Dict[str, Any] = None,
        limit: int = 50,
    ) -> List[Dict[str, Any]]:

        if not query or not query.strip():
            return []

        filters = filters or {}

        results = []

        if search_type in ["all", "media"]:

            media_records = self.media_repository.get_all(
                skip=0,
                limit=1000,
            )

            media_data = [
                self._media_to_dict(item)
                for item in media_records
            ]

            keyword_results = self.keyword_search.search(
                query,
                media_data,
            )

            for item in keyword_results:
                item["result_type"] = "media"

            results.extend(keyword_results)

        if search_type in ["all", "documents"]:

            document_records = self.document_repository.get_all(
                skip=0,
                limit=1000,
            )

            document_data = [
                self._document_to_dict(item)
                for item in document_records
            ]

            document_results = self.document_search.search(
                query,
                document_data,
            )

            for item in document_results:
                item["result_type"] = "document"

            results.extend(document_results)

        if filters:

            results = self._apply_filters(
                results,
                filters,
            )

        ranked_results = self.ranking.rank(
            results,
            limit=limit,
        )

        return ranked_results

    def _apply_filters(
        self,
        records: List[Dict[str, Any]],
        filters: Dict[str, Any],
    ):

        results = []

        for record in records:

            matches = True

            for field, expected in filters.items():

                if expected is None:
                    continue

                actual = record.get(field)

                if actual is None:
                    matches = False
                    break

                if str(expected).lower() not in str(actual).lower():
                    matches = False
                    break

            if matches:
                results.append(record)

        return results

    @staticmethod
    def _media_to_dict(media):

        return {
            "id": media.id,
            "title": media.title or media.filename,
            "filename": media.filename,
            "description": media.description,
            "species": media.species,
            "location": media.location,
            "programme": media.programme,
            "photographer": media.photographer,
            "media_type": media.media_type,
            "tags": media.tags or [],
            "google_drive_url": media.google_drive_url,
        }

    @staticmethod
    def _document_to_dict(document):

        return {
            "id": document.id,
            "title": document.title,
            "description": document.description,
            "category": document.category,
            "programme": document.programme,
            "tags": document.tags or [],
            "extracted_text": document.extracted_text or "",
            "google_drive_url": document.google_drive_url,
            "is_verified": document.is_verified,
            "verification_status": document.verification_status,
        }