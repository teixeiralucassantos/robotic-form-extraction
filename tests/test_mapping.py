from form_extraction.mapping import FieldMapping, apply_mapping


def test_apply_mapping_renames_fields():
    mappings = [FieldMapping("nome", "CUSTOMER_NAME")]
    result = apply_mapping({"nome": "Maria"}, mappings)
    assert result == {"CUSTOMER_NAME": "Maria"}


def test_apply_mapping_applies_formatter():
    mappings = [FieldMapping("valor", "VALOR", formatter=lambda v: f"{v:.2f}")]
    result = apply_mapping({"valor": 10}, mappings)
    assert result == {"VALOR": "10.00"}


def test_apply_mapping_skips_missing_source_field():
    mappings = [FieldMapping("inexistente", "X")]
    result = apply_mapping({"outro": 1}, mappings)
    assert result == {}
