approved_documents = {
    "wild seve": {
        "answer": "Wild Seve is a CWS initiative supporting communities affected by human-wildlife conflict.",
        "source": "CWS Wild Seve information"
    }
}

def fact_lookup(query):
    query = query.lower()

    for key, value in approved_documents.items():
        if key in query:
            return {
                "answer": value["answer"],
                "source": value["source"]
            }

    return {
        "answer": "No approved information found.",
        "source": None
    }
