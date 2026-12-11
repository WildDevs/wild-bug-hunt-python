class ValueCache:
    def __init__(self, loader):
        self.loader = loader
        self.values = {}
        self.loads = 0

    async def get(self, key):
        if key in self.values:
            return self.values[key]

        self.loads += 1
        value = await self.loader(key)
        self.values[key] = value
        return value
