"""Escreve registros mapeados num arquivo de largura fixa, formato comum
de importacao em lote de sistemas legados/ERP (ex.: SAP).
"""
from __future__ import annotations


class FieldTooWideError(ValueError):
    pass


def write_fixed_width(records: list[dict[str, str]], field_widths: dict[str, int], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for record in records:
            line_parts = []
            for field_name, width in field_widths.items():
                value = record.get(field_name, "")
                if len(value) > width:
                    raise FieldTooWideError(
                        f"valor do campo '{field_name}' ({len(value)} caracteres) "
                        f"excede a largura configurada ({width}): '{value}'"
                    )
                line_parts.append(value.ljust(width))
            f.write("".join(line_parts) + "\n")
