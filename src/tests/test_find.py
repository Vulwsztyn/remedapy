import remedapy as R


def is_even(x: int) -> bool:
    return x % 2 == 0


class TestFind:
    def test_data_first(self):
        # R.find(data, predicate);
        result = R.find([1, 3, 4, 6], is_even)
        assert result == 4

    def test_data_last(self):
        # R.find(predicate)(data);
        fn = R.find(is_even)
        result = R.pipe(
            [1, 3, 4, 6],
            fn,
        )
        assert result == 4
