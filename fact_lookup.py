
import re


def fact_lookup(query, documents):
    if not query or not query.strip():
        return {
            "answer": "Please enter a search query.",
            "sources": []
        }

    approved_docs = [
        doc for doc in documents
        if doc.get("is_verified") is True
        and str(doc.get("verification_status", "")).upper() == "VERIFIED"
        and doc.get("content")
        and doc.get("source")
    ]

    query_words = set(re.findall(r"\w+", query.lower()))

    if not query_words:
        return {
            "answer": "Please enter a valid search query.",
            "sources": []
        }

    results = []

    for doc in approved_docs:
        content_words = set(
            re.findall(r"\w+", doc["content"].lower())
        )

        if query_words.issubset(content_words):
            results.append(doc)

    if not results:
        return {
            "answer": "No matching information found in approved documents.",
            "sources": []
        }

    return {
        "answer": results[0]["content"],
        "sources": [
            doc["source"] for doc in results
        ]
    }
