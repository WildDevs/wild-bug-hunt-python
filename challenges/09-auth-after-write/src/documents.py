class DocumentStore:
    def __init__(self, documents=None):
        self.documents = {
            document["id"]: dict(document) for document in (documents or [])
        }

    def get(self, document_id):
        if document_id not in self.documents:
            raise KeyError(f"unknown document: {document_id}")
        return dict(self.documents[document_id])

    def save(self, document):
        self.documents[document["id"]] = dict(document)


def update_document(user, document_id, content, store):
    document = store.get(document_id)

    document["content"] = content
    store.save(document)

    if user.get("role") != "admin" and user["id"] != document["owner_id"]:
        raise PermissionError("forbidden")

    return document
