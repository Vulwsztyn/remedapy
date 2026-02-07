import remedapy as R


class TestToTitleCase:
    def test_data_first(self):
        # R.to_title_case(data);
        # R.to_title_case(data, { preserveConsecutiveUppercase });
        assert R.to_title_case('hello world') == 'Hello World'
        assert R.to_title_case('--foo-bar--') == 'Foo Bar'
        assert R.to_title_case('fooBar') == 'Foo Bar'
        assert R.to_title_case('__FOO_BAR__') == 'Foo Bar'
        assert R.to_title_case('XMLHttpRequest') == 'XML Http Request'
        assert R.to_title_case('XMLHttpRequest', preserveConsecutiveUppercase=False) == 'Xml Http Request'

    def test_data_last(self):
        # R.to_title_case()(data);
        # R.to_title_case({ preserveConsecutiveUppercase })(data);
        assert R.pipe('hello world', R.to_title_case()) == 'Hello World'
        assert R.pipe('--foo-bar--', R.to_title_case()) == 'Foo Bar'
        assert R.pipe('fooBar', R.to_title_case()) == 'Foo Bar'
        assert R.pipe('__FOO_BAR__', R.to_title_case()) == 'Foo Bar'
        assert R.pipe('XMLHttpRequest', R.to_title_case()) == 'XML Http Request'
