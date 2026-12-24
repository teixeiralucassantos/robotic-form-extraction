"""Validadores de valores ja transformados -- compostos com os templates
de extracao para rejeitar valores fora do esperado antes de seguirem
adiante no fluxo.
"""
from __future__ import annotations

import re
from typing import Any, Callable


def not_empty(value: Any) -> bool:
    return value is not None and str(value).strip() != ""


def numeric_range(min_value: float, max_value: float) -> Callable[[Any], bool]:
    def validator(value: Any) -> bool:
        try:
            number = float(value)
        except (TypeError, ValueError):
            return False
        return min_value <= number <= max_value
    return validator


def matches_regex(pattern: str) -> Callable[[Any], bool]:
    compiled = re.compile(pattern)

    def validator(value: Any) -> bool:
        return compiled.fullmatch(str(value)) is not None
    return validator
