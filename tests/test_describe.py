from fx import describe


def test_describe():
    assert describe(100, "USD", "EUR") == "100 US Dollar = 92.0 Euro"
