"""Mapeia os campos extraidos (nomes internos) para os nomes e formatos
de saida que um sistema de destino (ex.: arquivo de importacao em lote de
um ERP) exige.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass(frozen=True)
class FieldMapping:
    source_field: str
    target_field: str
    formatter: Callable[[Any], str] | None = None


def apply_mapping(values: dict, mappings: list[FieldMapping]) -> dict[str, str]:
    output: dict[str, str] = {}
    for mapping in mappings:
        if mapping.source_field not in values:
            continue
        raw_value = values[mapping.source_field]
        output[mapping.target_field] = mapping.formatter(raw_value) if mapping.formatter else str(raw_value)
    return output
