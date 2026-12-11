import asyncio
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cache import ValueCache


class CacheTests(unittest.TestCase):
    def test_concurrent_misses_run_loader_once(self):
        calls = 0

        async def loader(_key):
            nonlocal calls
            calls += 1
            await asyncio.sleep(0)
            return {"value": calls}

        cache = ValueCache(loader)

        async def run():
            return await asyncio.gather(cache.get("profile"), cache.get("profile"))

        first, second = asyncio.run(run())

        self.assertEqual(calls, 1)
        self.assertEqual(first, second)
        self.assertEqual(cache.loads, 1)

    def test_repeated_read_uses_cached_value(self):
        calls = 0

        async def loader(_key):
            nonlocal calls
            calls += 1
            return {"value": calls}

        cache = ValueCache(loader)
        first = asyncio.run(cache.get("profile"))
        second = asyncio.run(cache.get("profile"))

        self.assertEqual(first, second)
        self.assertEqual(calls, 1)

    def test_different_keys_load_independently(self):
        calls = 0

        async def loader(key):
            nonlocal calls
            calls += 1
            return {"key": key}

        cache = ValueCache(loader)
        first = asyncio.run(cache.get("one"))
        second = asyncio.run(cache.get("two"))

        self.assertEqual(first, {"key": "one"})
        self.assertEqual(second, {"key": "two"})
        self.assertEqual(calls, 2)


if __name__ == "__main__":
    unittest.main()
