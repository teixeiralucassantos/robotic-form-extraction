"""Orquestra o robo completo: extrai, valida e mapeia cada documento de
entrada, registrando sucesso ou falha de cada um -- um documento com erro
nunca derruba o lote inteiro, so e marcado como falho no relatorio final.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .extractor import extract_fields
from .mapping import FieldMapping, apply_mapping
from .templates import ExtractionTemplate


@dataclass(frozen=True)
class RecordResult:
    index: int
    status: str  # "success" ou "failed"
    mapped: dict | None
    errors: list[str]


@dataclass
class BatchResult:
    records: list[RecordResult] = field(default_factory=list)

    @property
    def success_count(self) -> int:
        return sum(1 for r in self.records if r.status == "success")

    @property
    def failure_count(self) -> int:
        return sum(1 for r in self.records if r.status == "failed")

    def successful_records(self) -> list[dict]:
        return [r.mapped for r in self.records if r.status == "success"]


class RoboticExtractionPipeline:
    def __init__(self, template: ExtractionTemplate, mappings: list[FieldMapping]):
        self._template = template
        self._mappings = mappings

    def run(self, texts: list[str]) -> BatchResult:
        records = []
        for index, text in enumerate(texts):
            extraction = extract_fields(text, self._template)
            if not extraction.ok:
                records.append(RecordResult(
                    index, "failed", None,
                    [f"{e.field_name}: {e.message}" for e in extraction.errors],
                ))
                continue
            mapped = apply_mapping(extraction.values, self._mappings)
            records.append(RecordResult(index, "success", mapped, []))
        return BatchResult(records)
