class AccountStore:
    def __init__(self, initial=None):
        self.accounts = {
            account_id: {"balance": balance}
            for account_id, balance in (initial or {}).items()
        }

    def get(self, account_id):
        if account_id not in self.accounts:
            raise KeyError(f"unknown account: {account_id}")
        return dict(self.accounts[account_id])

    def set(self, account_id, account):
        self.accounts[account_id] = dict(account)


def transfer(store, source_id, target_id, amount):
    source = store.get(source_id)
    target = store.get(target_id)

    try:
        store.set(source_id, {"balance": source["balance"] - amount})

        if amount > 1000:
            raise ValueError("transfer limit exceeded")

        store.set(target_id, {"balance": target["balance"] + amount})
        return {"source": source_id, "target": target_id, "amount": amount}
    except Exception:
        store.set(source_id, source)
        store.set(target_id, target)
        raise
