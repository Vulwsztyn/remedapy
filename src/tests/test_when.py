import remedapy as R


class TestWhen:
    def test_data_first(self):
        # when(data, predicate, onTrue, ...extraArgs)
        # when(data, predicate, { onTrue, onFalse }, ...extraArgs)
        # data = [1, None, 3]
        # assert R.when(data, R.is_none, R.constant(42));
        assert R.when(4, R.gt(3), R.add(1)) == 5
        assert R.when(2, R.gt(3), R.add(1)) == 2
        # assert R.when(data, R.is_string, (x, radix) => parseInt(x, radix), 10);

    def test_data_last(self):
        # when(predicate, onTrue)(data, ...extraArgs)
        # when(predicate, { onTrue, onFalse })(data, ...extraArgs)
        # assert R.pipe(data, R.when(is_none, constant(42)));
        # assert R.pipe(data, R.when((x) => x > 3, { onTrue: add(1), onFalse: multiply(2) }));
        # assert R.map(data, R.when(is_none, (x, index) => x + index))
        pass
