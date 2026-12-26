"""
Document search utilities.

Searches extracted text from PDFs, DOCX, PPTX,
and other supported document formats.
"""

import re
from typing import Any, Dict, Iterable, List


class DocumentSearch:
    """Searches indexed document content."""

    def search(
        self,
        query: str,
        documents: Iterable[Dict[str, Any]],
    ) -> List[Dict[str, Any]]:

        if not query or not query.strip():
            return []

        query = query.lower().strip()
        query_words = set(re.findall(r"\b[\w-]+\b", query))

        results = []

        for document in documents:

            extracted_text = document.get("extracted_text", "")

            if not extracted_text:
                continue

            text = str(extracted_text)
            text_lower = text.lower()

            if query not in text_lower and not query_words.intersection(
                set(re.findall(r"\b[\w-]+\b", text_lower))
            ):
                continue

            score = self._calculate_score(
                query_words=query_words,
                text=text_lower,
            )

            snippets = self._extract_snippets(
                text=text,
                query_words=query_words,
            )

            result = dict(document)

            result["_document_score"] = score
            result["_snippets"] = snippets

            results.append(result)

        results.sort(
            key=lambda item: item["_document_score"],
            reverse=True,
        )

        return results

    def _calculate_score(
        self,
        query_words: set,
        text: str,
    ) -> int:

        score = 0

        for word in query_words:
            occurrences = len(
                re.findall(
                    rf"\b{re.escape(word)}\b",
                    text,
                )
            )

            score += occurrences

        return score

    def _extract_snippets(
        self,
        text: str,
        query_words: set,
        snippet_length: int = 250,
        max_snippets: int = 3,
    ) -> List[str]:

        snippets = []
        text_lower = text.lower()

        for word in query_words:

            position = text_lower.find(word)

            if position == -1:
                continue

            start = max(0, position - snippet_length // 2)
            end = min(
                len(text),
                position + snippet_length // 2,
            )

            snippet = text[start:end].strip()

            if start > 0:
                snippet = "..." + snippet

            if end < len(text):
                snippet += "..."

            if snippet not in snippets:
                snippets.append(snippet)

            if len(snippets) >= max_snippets:
                break

        return snippets


def search_documents(
    query: str,
    documents: Iterable[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """Convenience function for document searching."""

    engine = DocumentSearch()

    return engine.search(
        query=query,
        documents=documents,
    )