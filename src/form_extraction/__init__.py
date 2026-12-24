"""Robo de extracao de campos de documentos estruturados, validacao e
exportacao para formato de importacao em lote de sistemas legados.
"""

from .batch_writer import FieldTooWideError, write_fixed_width
from .extractor import ExtractionResult, FieldExtractionError, extract_fields
from .mapping import FieldMapping, apply_mapping
from .pipeline import BatchResult, RecordResult, RoboticExtractionPipeline
from .templates import ExtractionTemplate, FieldRule

__all__ = [
    "FieldTooWideError", "write_fixed_width",
    "ExtractionResult", "FieldExtractionError", "extract_fields",
    "FieldMapping", "apply_mapping",
    "BatchResult", "RecordResult", "RoboticExtractionPipeline",
    "ExtractionTemplate", "FieldRule",
]
