"""Aplica um template de extracao a um texto: busca cada campo por regex,
transforma, valida, e devolve os valores extraidos junto com qualquer
erro encontrado no caminho -- sem nunca lancar excecao para fora, porque
documento malformado e o caso normal em RPA, nao uma excecao do sistema.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from .templates import ExtractionTemplate


@dataclass(frozen=True)
class FieldExtractionError:
    field_name: str
    message: str


@dataclass
class ExtractionResult:
    values: dict = field(default_factory=dict)
    errors: list[FieldExtractionError] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def extract_fields(text: str, template: ExtractionTemplate) -> ExtractionResult:
    result = ExtractionResult()
    for rule in template.fields:
        match = re.search(rule.pattern, text)
        if match is None:
            if rule.required:
                result.errors.append(FieldExtractionError(
                    rule.name, f"padrao nao encontrado para campo obrigatorio '{rule.name}'"
                ))
            continue

        raw_value = match.group(1) if match.groups() else match.group(0)

        try:
            value = rule.transform(raw_value) if rule.transform else raw_value
        except Exception as exc:
            result.errors.append(FieldExtractionError(
                rule.name, f"falha ao transformar campo '{rule.name}' (valor bruto '{raw_value}'): {exc}"
            ))
            continue

        invalid = next((v for v in rule.validators if not v(value)), None)
        if invalid is not None:
            result.errors.append(FieldExtractionError(
                rule.name, f"valor invalido para campo '{rule.name}': {value!r}"
            ))
            continue

        result.values[rule.name] = value

    return result
