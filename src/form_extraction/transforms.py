"""Transformacoes de valores brutos extraidos de texto para tipos Python,
no formato comum em documentos brasileiros (decimal com virgula, data
dd/mm/aaaa).
"""
from __future__ import annotations

from datetime import date


def parse_brazilian_decimal(raw: str) -> float:
    """Converte '1.234,56' (separador de milhar '.', decimal ',') para float."""
    cleaned = raw.strip().replace(".", "").replace(",", ".")
    return float(cleaned)


def parse_date_br(raw: str) -> date:
    parts = raw.strip().split("/")
    if len(parts) != 3:
        raise ValueError(f"data fora do formato dd/mm/aaaa: '{raw}'")
    day, month, year = parts
    return date(int(year), int(month), int(day))


def normalize_whitespace(raw: str) -> str:
    return " ".join(raw.split())


def digits_only(raw: str) -> str:
    return "".join(c for c in raw if c.isdigit())
