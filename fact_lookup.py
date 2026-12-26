import re


def fact_lookup(query, documents):
    if not query or not query.strip():
        return {
            "answer": "Please enter a search query.",
            "sources": []
        }

    # Only retrieve approved and verified documents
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
        # Split document into individual sentences
        sentences = re.split(r'(?<=[.!?])\s+', doc["content"])

        for sentence in sentences:
            sentence_words = set(
                re.findall(r"\w+", sentence.lower())
            )

            # Return only sentences containing all query words
            if query_words.issubset(sentence_words):
                results.append({
                    "answer": sentence.strip(),
                    "source": doc["source"]
                })

    if not results:
        return {
            "answer": "No matching information found in approved documents.",
            "sources": []
        }

    return {
        "answer": " ".join(item["answer"] for item in results),
        "sources": list(dict.fromkeys(
            item["source"] for item in results
        ))
    }