import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from orders import GatewayTimeout, submit_order


class Gateway:
    def __init__(self):
        self.charges = []
        self.seen = {}

    def charge(self, payload):
        key = payload.get("idempotency_key")
        if key and key in self.seen:
            return self.seen[key]

        receipt = {"id": f"ch_{len(self.charges) + 1}"}
        self.charges.append({"amount": payload["amount"], "idempotency_key": key})
        if key:
            self.seen[key] = receipt

        if len(self.charges) == 1:
            raise GatewayTimeout("gateway timeout")

        return receipt


class DeclinedGateway:
    def __init__(self):
        self.calls = 0

    def charge(self, _payload):
        self.calls += 1

        class Declined(Exception):
            code = "DECLINED"

        raise Declined("card declined")


class OrderTests(unittest.TestCase):
    def test_timeout_retries_without_charging_twice(self):
        store = {}
        gateway = Gateway()

        order = submit_order(
            {"amount": 4900, "idempotency_key": "order-42"}, store, gateway
        )

        self.assertEqual(len(gateway.charges), 1)
        self.assertEqual(len(store), 1)
        self.assertEqual(order["id"], "ch_1")

    def test_declined_payment_is_not_retried(self):
        store = {}
        gateway = DeclinedGateway()

        with self.assertRaisesRegex(Exception, "card declined"):
            submit_order(
                {"amount": 1900, "idempotency_key": "order-43"}, store, gateway
            )

        self.assertEqual(gateway.calls, 1)
        self.assertEqual(store, {})


if __name__ == "__main__":
    unittest.main()
