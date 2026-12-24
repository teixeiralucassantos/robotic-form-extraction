from form_extraction.extractor import extract_fields
from form_extraction.templates import ExtractionTemplate, FieldRule
from form_extraction.validators import numeric_range


def test_extract_fields_success():
    template = ExtractionTemplate(name="t", fields=[
        FieldRule(name="nome", pattern=r"Nome:\s*(\w+)"),
        FieldRule(name="idade", pattern=r"Idade:\s*(\d+)", transform=int),
    ])
    result = extract_fields("Nome: Maria\nIdade: 30", template)
    assert result.ok is True
    assert result.values == {"nome": "Maria", "idade": 30}


def test_extract_fields_missing_required_field_is_an_error():
    template = ExtractionTemplate(name="t", fields=[FieldRule(name="nome", pattern=r"Nome:\s*(\w+)", required=True)])
    result = extract_fields("sem nenhum campo aqui", template)
    assert result.ok is False
    assert "nome" in result.errors[0].field_name


def test_extract_fields_missing_optional_field_is_not_an_error():
    template = ExtractionTemplate(name="t", fields=[FieldRule(name="apelido", pattern=r"Apelido:\s*(\w+)", required=False)])
    result = extract_fields("sem apelido aqui", template)
    assert result.ok is True
    assert "apelido" not in result.values


def test_extract_fields_transform_failure_is_reported():
    template = ExtractionTemplate(name="t", fields=[FieldRule(name="idade", pattern=r"Idade:\s*(\w+)", transform=int)])
    result = extract_fields("Idade: trinta", template)
    assert result.ok is False
    assert "idade" in result.errors[0].field_name
    assert "transformar" in result.errors[0].message


def test_extract_fields_validator_failure_is_reported():
    template = ExtractionTemplate(
        name="t",
        fields=[FieldRule(name="idade", pattern=r"Idade:\s*(\d+)", transform=int, validators=[numeric_range(0, 120)])],
    )
    result = extract_fields("Idade: 999", template)
    assert result.ok is False
    assert "invalido" in result.errors[0].message


def test_extract_fields_uses_whole_match_when_no_capture_group():
    template = ExtractionTemplate(name="t", fields=[FieldRule(name="codigo", pattern=r"ABC\d{3}")])
    result = extract_fields("codigo: ABC123 fim", template)
    assert result.values["codigo"] == "ABC123"
