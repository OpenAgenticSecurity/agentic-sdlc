# Candidate Assurance Claim Interchange v1

This is a **minimal interoperability envelope**, not an evidence issuer, authentication protocol, verifier or protected approval system. It is not a replacement for existing contract suites or product-owned authority.

The schema at [schema/assurance-claim.v1.schema.json](schema/assurance-claim.v1.schema.json) carries one bounded claim with its subject, exact-or-explicitly-identified revision, environment, assertion, status, evidence locators, observer and `does_not_prove`. See [valid fixture](fixtures/valid/local-fixture.json) and invalid mutation fixtures.

A `PASS` must have an evidence locator, but a locator **does not establish independent observation**. Every claim in this experimental interchange must set `trusted=false`. `independently_observed` and `protected_enforcement` are declared authority classes, not properties this schema can substantiate. A consumer must independently authenticate provenance, revision binding, observed effects and policy before acting on any such claim. Other vocabularies such as `PARTIAL`, `ERROR`, `CONFLICT` and `NOT_APPLICABLE` require explicit lossless adapters rather than mapping to `PASS`.

**Validate:** `python3 -m pytest -q tests/test_assurance_claim_schema.py` (the repository's pinned test dependencies include `jsonschema`).

**Ownership:** agentic-sdlc publishes this candidate carrier for engineering experiments; `deps` owns its current `deps.pcd.receipt.v1` format, Runtime Patterns owns DEF/PAT/CHK, and Design Engineering owns its local audit. No migration or runtime compatibility is implied until a specific adapter and negative contract tests exist. Do not treat GitHub/CI producer identity, SHA digest, or a model assertion as trusted simply because a report is schema-valid.
