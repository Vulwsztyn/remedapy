from collections.abc import Iterable

import remedapy as R


class TestFilter:
    def test_data_first(self):
        # R.filter(data, predicate);

        assert list(R.filter([1, 2, 3], lambda x: x % 2 == 1)) == [1, 3]
        x: Iterable[int] = R.filter([1, 2, 3], R.gt(2))
        assert list(x) == [3]

    def test_data_last(self):
        # R.filter(callbackfn)(data);
        def is_odd(x: int) -> bool:
            return x % 2 == 1

        assert R.pipe([1, 2, 3], R.filter(is_odd), list) == [1, 3]

    def test_more_params(self):
        assert list(R.filter([1, 2, 3], lambda _, i: i % 2 == 1)) == [2]
        assert list(R.filter([1, 2, 4, 5], lambda x, _, z: x + 1 in z)) == [1, 4]
