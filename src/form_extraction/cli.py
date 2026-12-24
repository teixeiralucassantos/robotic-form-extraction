"""CLI: le todos os .txt de um diretorio como notas fiscais, extrai,
valida, mapeia e escreve um arquivo de importacao de largura fixa, alem
de um relatorio JSON de reconciliacao (quantos sucesso/falha e por que).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .batch_writer import write_fixed_width
from .pipeline import RoboticExtractionPipeline
from .templates_catalog import build_invoice_mapping, build_invoice_template

_FIELD_WIDTHS = {"NUM_NOTA": 10, "CNPJ": 14, "DT_EMISSAO": 8, "VALOR": 12}


def run_cli(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Robo de extracao de notas fiscais para importacao em lote")
    parser.add_argument("--input-dir", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)

    input_dir = Path(args.input_dir)
    txt_files = sorted(input_dir.glob("*.txt"))
    texts = [f.read_text(encoding="utf-8") for f in txt_files]

    pipeline = RoboticExtractionPipeline(build_invoice_template(), build_invoice_mapping())
    batch = pipeline.run(texts)

    write_fixed_width(batch.successful_records(), _FIELD_WIDTHS, args.output)

    report = {
        "total": len(batch.records),
        "sucesso": batch.success_count,
        "falha": batch.failure_count,
        "falhas_detalhadas": [
            {"arquivo": txt_files[r.index].name, "erros": r.errors}
            for r in batch.records if r.status == "failed"
        ],
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if batch.failure_count == 0 else 1


def main() -> None:
    sys.exit(run_cli())


if __name__ == "__main__":
    main()
