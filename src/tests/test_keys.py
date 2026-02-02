import remedapy as R


class TestKeys:
    def test_data_first(self):
        # R.keys(source)
        assert list(R.keys(['x', 'y', 'z'])) == ['0', '1', '2']
        assert list(R.keys({'a': 'x', 'b': 'y', '5': 'z'})) == ['a', 'b', '5']

    def test_data_last(self):
        # R.keys()(source)
        assert R.pipe(['x', 'y', 'z'], R.keys(), list) == ['0', '1', '2']
        assert R.pipe({'a': 'x', 'b': 'y', '5': 'z'}, R.keys(), list) == ['a', 'b', '5']
