import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from transfers import AccountStore, transfer


class TransferTests(unittest.TestCase):
    def test_valid_transfer_updates_both_accounts(self):
        store = AccountStore({"alice": 100, "bob": 20})

        transfer(store, "alice", "bob", 30)

        self.assertEqual(store.get("alice"), {"balance": 70})
        self.assertEqual(store.get("bob"), {"balance": 50})

    def test_rejected_transfer_does_not_keep_debit(self):
        store = AccountStore({"alice": 100, "bob": 20})

        with self.assertRaisesRegex(ValueError, "transfer limit exceeded"):
            transfer(store, "alice", "bob", 1500)

        self.assertEqual(store.get("alice"), {"balance": 100})
        self.assertEqual(store.get("bob"), {"balance": 20})

    def test_rejected_transfer_leaves_unrelated_account_untouched(self):
        store = AccountStore({"alice": 100, "bob": 20, "carol": 5})

        with self.assertRaisesRegex(ValueError, "limit"):
            transfer(store, "alice", "bob", 5000)

        self.assertEqual(store.get("carol"), {"balance": 5})


if __name__ == "__main__":
    unittest.main()
