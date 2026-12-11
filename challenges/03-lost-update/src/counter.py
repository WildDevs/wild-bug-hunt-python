import asyncio


class Counter:
    def __init__(self, store=None):
        self.store = store or MemoryStore()
        self.lock = asyncio.Lock()

    async def increment(self):
        async with self.lock:
            current = await self.store.read()
            await self.store.write(current + 1)

    async def value(self):
        return await self.store.read()


class MemoryStore:
    def __init__(self):
        self.value = 0

    async def read(self):
        await asyncio.sleep(0)
        return self.value

    async def write(self, value):
        await asyncio.sleep(0)
        self.value = value
