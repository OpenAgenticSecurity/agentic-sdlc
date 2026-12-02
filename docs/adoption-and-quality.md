# Adoption and Quality Lanes

**Status:** guidance for adopters; not a new enforcement standard. **中文:** [adoption-and-quality.zh.md](adoption-and-quality.zh.md).

## 1. Start with a decision, not a framework migration

Use `agentic-sdlc` when a coding agent edits a repository and you need its claims, test coverage, and merge boundary checked. You do **not** need to replace the coding agent, its model, or your existing CI. Start with the smallest lane that addresses a real risk:

| Need | Entry | What the evidence actually shows |
|---|---|---|
| Understand existing gaps | `python3 scripts/audit-repo.py /path/to/repo --format json` | Candidate static findings on inspected files; check `derived_status` |
| Give the agent scoped instructions | Install only the relevant `skills/` | Guidance read by the agent, not independently enforced policy |
| Add repository-local guardrails | `scripts/bootstrap.sh --profile L0 --target /path/to/repo --dry-run` | Proposed files and commands, without changing the target |
| Add team CI | Bootstrap L1 with the real stack and test commands | Candidate checks on a pinned revision |
| Protect merges | Configure external branch protection/rulesets, status-source binding, and independent reviewers | Actual server-side enforcement must be verified independently |

Do not interpret a zero process exit code as the absence of unexamined code: check `derived_status` and coverage. When complete static coverage is required, use `python3 scripts/audit-repo.py /path/to/repo --require-complete-scan` or set `require-complete-scan: 'true'` on the composite Action. This rejects partial coverage without changing advisory defaults. `PASS` is a statement about specific rules and observations, not proof of secure software.

## 2. Golden path: from task to independently reviewed change

1. **Bind reality.** Capture task, target repository, base/head revision, affected components and actual tests; do not use an unpinned remote `main` as a permanent instruction source.
2. **Produce a candidate.** Let the coding agent work in an isolated branch/worktree. Apply `secure-vibe-coding` only when its risk triggers are present.
3. **Check the implementation.** Run the product's actual build, lint, type checks and tests, plus the repo self-audit and PR-diff referee.
4. **Verify the claim.** Record the exact head SHA, execution commands, outcomes, skipped checks and `does_not_prove`. A model's assertion that it ran a test is not evidence.
5. **Protect the boundary.** Configure a server-side required check and independent review. Candidate workflow code and local hooks are not authoritative.
6. **Observe after release.** Turn verified incidents into negative regression tests and targeted checklist updates.

Success means a first-time adopter can reproduce one blocked negative test, locate the evidence, and explain which actions remain uncontrolled.

## 3. Optional product-experience quality lane

Functional safety and user-facing quality are different acceptance dimensions. If the change includes UI, the product may add a **separate** design/experience lane to its own CI or human review:

- **Deterministic signals:** rendered screenshot presence, overflow, missing image text alternatives, selected accessibility checks, interaction state coverage and regression tests.
- **Human/subjective signals:** task clarity, hierarchy, usability and aesthetics; comparisons must state the evaluation context and reviewer.
- **Evidence:** captured URL, viewport, state, screenshot digest, tool version, exact revision and limits.
- **Decision:** missing observation is `NOT_RUN` or `UNKNOWN`, never `PASS`. A high subjective aesthetic score must not erase a critical functional or security failure.

A separate project may implement this lane; it is optional and does not become an SDLC security guarantee just because it shares evidence conventions. Do not make installation of a private or third-party design harness a prerequisite for this repository's public bootstrap.

## 4. The adjoining runtime problem

When the software being delivered **is an agent runtime**, use [production-agent-patterns](https://github.com/OpenAgenticSecurity/production-agent-patterns) to choose a failure (DEF), hardening (PAT), and validation (CHK). Verify the runtime in its own environment; this repository governs how a remediation is developed, reviewed and delivered.

The two repositories use different L1/L2 levels; do not combine them into a single unqualified score. Identify delivery assurance and runtime assurance separately.

## 5. A useful assurance claim

A meaningful report answers: **what was asserted, on which exact revision and environment, under which authority, by which independent observer, with which exclusions?**

The minimum decision vocabulary is `PASS`, `FAIL`, `NOT_RUN`, `UNKNOWN`, and `WAIVED`; never map unknown or skipped work to success. These are conceptual adoption guidelines, not a new versioned cross-repository schema or a trusted receipt service.

## 6. What this does not prove

Installing Skills does not force an agent to obey them. Running candidate checks does not demonstrate protected branch configuration. A screenshot does not prove a UI is usable. Local evidence hashes establish byte consistency, not independent provenance or runtime truth. A good result on a fixture does not establish production assurance.
