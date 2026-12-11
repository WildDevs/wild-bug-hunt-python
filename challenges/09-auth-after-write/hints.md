# Hints

## Hint 1

Follow the order of operations in `update_document`. Which side effect happens
before the permission check?

## Hint 2

An authorization failure must not leave a write behind. The check belongs before
the content assignment and before `store.save`.

## Hint 3

Move the owner/admin check directly after `store.get`. Keep the same
`PermissionError("forbidden")`.
