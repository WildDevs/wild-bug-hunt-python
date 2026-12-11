class GatewayTimeout(Exception):
    code = "TIMEOUT"


def submit_order(order, store, gateway, retries=1):
    last_error = None

    for _attempt in range(retries + 1):
        try:
            receipt = gateway.charge(
                {
                    "amount": order["amount"],
                    "idempotency_key": order["idempotency_key"],
                }
            )
            stored = {
                "id": receipt["id"],
                "amount": order["amount"],
                "idempotency_key": order["idempotency_key"],
            }
            store[stored["id"]] = stored
            return stored
        except Exception as error:
            last_error = error
            if getattr(error, "code", None) != "TIMEOUT":
                break

    if last_error is not None:
        raise last_error

    raise RuntimeError("order failed without an error")
