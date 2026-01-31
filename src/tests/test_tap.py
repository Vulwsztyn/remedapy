from typing import Any

import remedapy as R


class Spy:
    def __init__(self):
        self.calls: list[tuple[Any, ...]] = []

    def __call__(self, *args: Any):
        self.calls.append(args)


class TestTap:
    def test_data_first(self):
        # R.tap(value, fn);
        spy = Spy()
        assert R.tap('foo', spy) == 'foo'
        assert spy.calls == [('foo',)]

    def test_data_last(self):
        # R.tap(fn)(value);
        spy = Spy()

        def bigger_than_zero(n: int) -> bool:
            return n > 0

        def times_two(n: int) -> int:
            return n * 2

        assert R.pipe(
            [-5, -1, 2, 3],
            R.filter(bigger_than_zero),
            list,
            R.tap(spy),
            R.map(times_two),
            list,
        ) == [4, 6]
        assert spy.calls == [([2, 3],)]
