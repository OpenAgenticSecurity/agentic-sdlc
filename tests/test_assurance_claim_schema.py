"""Candidate evidence interchange tests; JSON Schema does not authenticate evidence."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1] / "standards" / "assurance"


def test_assurance_claim_interchange_schema_and_mutations():
    schema = json.loads((ROOT / "schema/assurance-claim.v1.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    good = sorted((ROOT / "fixtures/valid").glob("*.json"))
    bad = sorted((ROOT / "fixtures/invalid").glob("*.json"))
    assert good and bad
    for path in good:
        assert not list(validator.iter_errors(json.loads(path.read_text()))), path
    for path in bad:
        assert list(validator.iter_errors(json.loads(path.read_text()))), path


def test_schema_rejects_untrusted_promotion_and_claim_without_observation():
    schema = json.loads((ROOT / "schema/assurance-claim.v1.schema.json").read_text())
    validator = Draft202012Validator(schema)
    fixture = json.loads((ROOT / "fixtures/valid/local-fixture.json").read_text())
    for mutation in [
        {**fixture, "trusted": True},
        {**fixture, "trusted": True, "authority": "protected_enforcement"},
        {**fixture, "evidence": []},
        {**fixture, "status": "NOT_RUN", "reason": None},
        {**fixture, "status": "UNKNOWN", "evidence": [], "reason": ""},
    ]:
        assert not validator.is_valid(mutation)
