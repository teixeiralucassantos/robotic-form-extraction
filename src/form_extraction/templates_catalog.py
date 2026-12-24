"""Template de exemplo pronto para uso: extracao de nota fiscal simples
em texto, usado pelos testes e pelo CLI como demonstracao concreta.
"""
from __future__ import annotations

from .mapping import FieldMapping
from .templates import ExtractionTemplate, FieldRule
from .transforms import digits_only, normalize_whitespace, parse_brazilian_decimal, parse_date_br
from .validators import matches_regex, not_empty, numeric_range


def build_invoice_template() -> ExtractionTemplate:
    return ExtractionTemplate(
        name="nota_fiscal_simples",
        fields=[
            FieldRule(
                name="numero_nota",
                pattern=r"Nota Fiscal:\s*(\d+)",
                transform=normalize_whitespace,
                validators=[not_empty, matches_regex(r"\d+")],
            ),
            FieldRule(
                name="cnpj_emissor",
                pattern=r"CNPJ:\s*([\d./-]+)",
                transform=digits_only,
                validators=[matches_regex(r"\d{14}")],
            ),
            FieldRule(
                name="data_emissao",
                pattern=r"Data de Emissao:\s*(\d{2}/\d{2}/\d{4})",
                transform=parse_date_br,
            ),
            FieldRule(
                name="valor_total",
                pattern=r"Valor Total:\s*R\$\s*([\d.,]+)",
                transform=parse_brazilian_decimal,
                validators=[numeric_range(0.01, 1_000_000.0)],
            ),
        ],
    )


def build_invoice_mapping() -> list[FieldMapping]:
    return [
        FieldMapping("numero_nota", "NUM_NOTA"),
        FieldMapping("cnpj_emissor", "CNPJ"),
        FieldMapping("data_emissao", "DT_EMISSAO", formatter=lambda d: d.strftime("%Y%m%d")),
        FieldMapping("valor_total", "VALOR", formatter=lambda v: f"{v:.2f}"),
    ]
