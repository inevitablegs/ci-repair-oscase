from fx import convert


def test_convert():
    assert convert(100, "USD", "EUR") == 92.0
    assert convert(92, "EUR", "USD") == 100.0
