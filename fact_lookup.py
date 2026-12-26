
import re


def fact_lookup(query, documents):
    """
    Search approved CWS documents only.
    Each document must contain:
    content, source, approval_status
    """

    if not query or not query.strip():
        return {
            "answer": "Please enter a search query.",
            "sources": []
        }

    # Include only documents explicitly marked approved
    approved_docs = [
        doc for doc in documents
        if doc.get("approval_status", "").lower() == "approved"
        and doc.get("content")
        and doc.get("source")
    ]

    query_words = set(re.findall(r"\w+", query.lower()))
    results = []

    for doc in approved_docs:
        content = doc["content"]
        content_words = set(
            re.findall(r"\w+", content.lower())
        )

        # Match all query words
        if query_words.issubset(content_words):
            results.append({
                "answer": content,
                "source": doc["source"]
            })

    if not results:
        return {
            "answer": (
                "No matching information found "
                "in approved documents."
            ),
            "sources": []
        }

    return {
        "answer": results[0]["answer"],
        "sources": [
            result["source"] for result in results
        ]
    }
