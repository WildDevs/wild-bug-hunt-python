# Hints

## Hint 1

List every field that `submit_order` sends to `gateway.charge`.

## Hint 2

The idempotency key is part of the order and the stored order, but it is missing
from the gateway payload.

## Hint 3

Forward `order["idempotency_key"]` in the charge payload. The gateway already
returns the original receipt for a repeated key.
