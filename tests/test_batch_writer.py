import pytest

from form_extraction.batch_writer import FieldTooWideError, write_fixed_width


def test_write_fixed_width_pads_values(tmp_path):
    path = tmp_path / "out.txt"
    write_fixed_width(
        [{"A": "1", "B": "xy"}],
        {"A": 3, "B": 4},
        str(path),
    )
    content = path.read_text(encoding="utf-8")
    assert content == "1  xy  \n"


def test_write_fixed_width_multiple_records(tmp_path):
    path = tmp_path / "out.txt"
    write_fixed_width(
        [{"A": "1"}, {"A": "22"}],
        {"A": 2},
        str(path),
    )
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines == ["1 ", "22"]


def test_write_fixed_width_raises_when_value_exceeds_width(tmp_path):
    path = tmp_path / "out.txt"
    with pytest.raises(FieldTooWideError):
        write_fixed_width([{"A": "muito-longo"}], {"A": 3}, str(path))


def test_write_fixed_width_missing_field_becomes_blank(tmp_path):
    path = tmp_path / "out.txt"
    write_fixed_width([{}], {"A": 3}, str(path))
    assert path.read_text(encoding="utf-8") == "   \n"
