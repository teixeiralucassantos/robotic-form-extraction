from form_extraction.pipeline import RoboticExtractionPipeline
from form_extraction.templates_catalog import build_invoice_mapping, build_invoice_template

_VALID_INVOICE = """
Nota Fiscal: 123456
CNPJ: 12.345.678/0001-90
Data de Emissao: 10/03/2024
Valor Total: R$ 1.250,90
"""

_INVALID_INVOICE = "documento sem nenhum campo reconhecivel"


def test_pipeline_processes_valid_and_invalid_documents():
    pipeline = RoboticExtractionPipeline(build_invoice_template(), build_invoice_mapping())
    batch = pipeline.run([_VALID_INVOICE, _INVALID_INVOICE])

    assert batch.success_count == 1
    assert batch.failure_count == 1

    success_record = batch.records[0]
    assert success_record.status == "success"
    assert success_record.mapped == {
        "NUM_NOTA": "123456",
        "CNPJ": "12345678000190",
        "DT_EMISSAO": "20240310",
        "VALOR": "1250.90",
    }

    failed_record = batch.records[1]
    assert failed_record.status == "failed"
    assert len(failed_record.errors) > 0


def test_pipeline_successful_records_excludes_failures():
    pipeline = RoboticExtractionPipeline(build_invoice_template(), build_invoice_mapping())
    batch = pipeline.run([_VALID_INVOICE, _INVALID_INVOICE])
    assert len(batch.successful_records()) == 1
