"""Templates de extracao: cada campo tem um padrao de busca, se e
obrigatorio, uma transformacao opcional e validadores opcionais -- a
mesma ideia de "template de documento" usada em ferramentas de RPA para
descrever onde cada informacao fica dentro de um layout de texto.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass(frozen=True)
class FieldRule:
    name: str
    pattern: str
    required: bool = True
    transform: Callable[[str], Any] | None = None
    validators: list[Callable[[Any], bool]] = field(default_factory=list)


@dataclass(frozen=True)
class ExtractionTemplate:
    name: str
    fields: list[FieldRule]
