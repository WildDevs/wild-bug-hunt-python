import asyncio
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from counter import Counter


class CounterTests(unittest.TestCase):
    def test_two_concurrent_increments_are_counted(self):
        counter = Counter()

        async def run():
            await asyncio.gather(counter.increment(), counter.increment())

        asyncio.run(run())
        self.assertEqual(asyncio.run(counter.value()), 2)

    def test_many_concurrent_increments_are_counted(self):
        counter = Counter()

        async def run():
            await asyncio.gather(*(counter.increment() for _ in range(10)))

        asyncio.run(run())
        self.assertEqual(asyncio.run(counter.value()), 10)

    def test_sequential_increments_still_work(self):
        counter = Counter()

        async def run():
            await counter.increment()
            await counter.increment()

        asyncio.run(run())
        self.assertEqual(asyncio.run(counter.value()), 2)


if __name__ == "__main__":
    unittest.main()
