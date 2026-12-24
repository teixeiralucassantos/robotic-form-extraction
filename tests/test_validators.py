from form_extraction.validators import matches_regex, not_empty, numeric_range


def test_not_empty():
    assert not_empty("algo") is True
    assert not_empty("") is False
    assert not_empty("   ") is False
    assert not_empty(None) is False


def test_numeric_range_inside_and_outside_bounds():
    validator = numeric_range(0, 100)
    assert validator(50) is True
    assert validator(0) is True
    assert validator(100) is True
    assert validator(101) is False
    assert validator(-1) is False


def test_numeric_range_rejects_non_numeric():
    validator = numeric_range(0, 100)
    assert validator("abc") is False


def test_matches_regex_requires_full_match():
    validator = matches_regex(r"\d{14}")
    assert validator("12345678901234") is True
    assert validator("123") is False
    assert validator("1234567890123a") is False
