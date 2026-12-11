import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from documents import DocumentStore, update_document


def make_store():
    return DocumentStore(
        [{"id": "doc-1", "owner_id": "alice", "content": "original"}]
    )


class DocumentTests(unittest.TestCase):
    def test_owner_can_update_document(self):
        store = make_store()

        updated = update_document(
            {"id": "alice", "role": "member"}, "doc-1", "updated", store
        )

        self.assertEqual(updated["content"], "updated")
        self.assertEqual(store.get("doc-1")["content"], "updated")

    def test_admin_can_update_document(self):
        store = make_store()

        update_document({"id": "root", "role": "admin"}, "doc-1", "moderated", store)

        self.assertEqual(store.get("doc-1")["content"], "moderated")

    def test_forbidden_update_does_not_change_document(self):
        store = make_store()

        with self.assertRaisesRegex(PermissionError, "forbidden"):
            update_document(
                {"id": "bob", "role": "member"}, "doc-1", "stolen", store
            )

        self.assertEqual(store.get("doc-1")["content"], "original")


if __name__ == "__main__":
    unittest.main()
