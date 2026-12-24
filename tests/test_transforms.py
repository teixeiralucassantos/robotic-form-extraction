from datetime import date

import pytest

from form_extraction.transforms import digits_only, normalize_whitespace, parse_brazilian_decimal, parse_date_br


def test_parse_brazilian_decimal_with_thousands_separator():
    assert parse_brazilian_decimal("1.234,56") == 1234.56


def test_parse_brazilian_decimal_without_thousands_separator():
    assert parse_brazilian_decimal("99,90") == 99.90


def test_parse_date_br():
    assert parse_date_br("25/12/2024") == date(2024, 12, 25)


def test_parse_date_br_rejects_malformed_input():
    with pytest.raises(ValueError):
        parse_date_br("2024-12-25")


def test_normalize_whitespace_collapses_multiple_spaces():
    assert normalize_whitespace("  a    b\tc  ") == "a b c"


def test_digits_only_strips_punctuation():
    assert digits_only("12.345.678/0001-90") == "12345678000190"
