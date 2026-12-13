from pathlib import Path

DATA = Path(__file__).parent / "data"


def _rows(name):
    lines = (DATA / name).read_text(encoding="utf-8").splitlines()
    return [line.split(",") for line in lines[1:] if line.strip()]


def load_rates():
    return {code: float(rate) for code, rate in _rows("rates.csv")}


def currency_names():
    return dict(_rows("currencies.csv"))


def convert(amount, frm, to):
    rates = load_rates()
    return round(amount / rates[frm] * rates[to], 2)


def describe(amount, frm, to):
    names = currency_names()
    return f"{amount} {names[frm]} = {convert(amount, frm, to)} {names[to]}"
