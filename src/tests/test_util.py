from remedapy.util import is_persisted


class TestUtil:
    def test_is_persisted(self):
        assert is_persisted([])
        assert is_persisted(())
        assert is_persisted(range(5))
        assert not is_persisted(x for x in range(5))
