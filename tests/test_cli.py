import json

from form_extraction.cli import run_cli

_VALID_INVOICE = """Nota Fiscal: 999
CNPJ: 11.222.333/0001-44
Data de Emissao: 01/01/2024
Valor Total: R$ 500,00
"""


def test_cli_processes_directory_and_writes_fixed_width_file(tmp_path, capsys):
    input_dir = tmp_path / "docs"
    input_dir.mkdir()
    (input_dir / "nota1.txt").write_text(_VALID_INVOICE, encoding="utf-8")
    (input_dir / "nota2.txt").write_text("documento invalido", encoding="utf-8")

    output_path = tmp_path / "saida.txt"
    exit_code = run_cli(["--input-dir", str(input_dir), "--output", str(output_path)])

    assert exit_code == 1  # uma das duas notas falhou
    assert output_path.exists()
    output_content = output_path.read_text(encoding="utf-8")
    assert "999" in output_content

    captured = capsys.readouterr()
    report = json.loads(captured.out)
    assert report["total"] == 2
    assert report["sucesso"] == 1
    assert report["falha"] == 1
    assert report["falhas_detalhadas"][0]["arquivo"] == "nota2.txt"
