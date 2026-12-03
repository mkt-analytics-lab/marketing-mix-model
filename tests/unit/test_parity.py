"""Training-serving parity: serving must accept exactly what training uses."""

from marketing_mix_model.data.ingest import FEATURE_COLUMNS
from marketing_mix_model.serving.schemas import Record


def test_api_schema_matches_training_features():
    assert list(Record.model_fields) == FEATURE_COLUMNS
