def load_documents():
    documents = [
        "Document 1: Introduction to AI Agents",
        "Document 2: Understanding RAG",
        "Document 3: Vector Databases"
    ]

    return documents


if __name__ == "__main__":
    docs = load_documents()

    for doc in docs:
        print(doc)