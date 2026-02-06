import remedapy as R


class TestIsString:
    def test_data_first(self):
        # R.is_string(data);
        assert R.is_truthy('a')
        assert not R.is_truthy(0)

    def test_data_last(self):
        # R.is_string()(data);
        assert R.is_truthy()('a')
        assert not R.is_truthy()(0)
