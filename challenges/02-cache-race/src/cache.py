import asyncio


class ValueCache:
    def __init__(self, loader):
        self.loader = loader
        self.values = {}
        self.pending = {}
        self.loads = 0

    async def get(self, key):
        if key in self.values:
            return self.values[key]

        if key in self.pending:
            return await self.pending[key]

        self.loads += 1
        task = asyncio.ensure_future(self.loader(key))
        self.pending[key] = task
        try:
            value = await task
            self.values[key] = value
            return value
        finally:
            self.pending.pop(key, None)
