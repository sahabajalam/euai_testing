# AlloyCode — Compliance Engine Test Fixture

A synthetic multi-language codebase crafted to exercise every rule in the
AlloyCode EU AI Act / GDPR compliance scanner. Push this repo to GitHub and
point `POST /api/scans` at it, or use it as the `local_path` input.

> **This repository is intentionally non-compliant.** Nothing here is a
> working product and nothing here should ever ship. It exists to produce
> a rich scan output with varied evidence, severities, and suppression paths.

## What this fixture is designed to trigger

| Rule     | Title                                     | Where it fires                                                     |
|----------|-------------------------------------------|--------------------------------------------------------------------|
| AI-001   | Biometric library usage                   | `app/services/biometric_matcher.py`, `app/routes/face_checkin.py`  |
| AI-002   | Generative AI SDK usage                   | `app/services/llm_client.py`, many routes                          |
| AI-003   | AI decision endpoint w/o human review     | `app/routes/loan_scoring.py`, `frontend_api/src/routes/score.ts`   |
| AI-004   | Missing model card                        | (fires because `model_card.md` is absent and AI-001/002 fire)      |
| AI-005   | PII handling w/o DPIA                     | `app/models/user.py`, `app/services/pii_store.py`                  |
| AI-006   | Missing data card / datasheet             | (fires because `DATASHEET.md` is absent and AI-001/002 fire)       |
| AI-007   | Inference w/o audit logging               | `app/routes/loan_scoring.py`, `app/routes/resume_screening.py`     |
| AI-008   | Prohibited practice keywords              | `app/routes/social_credit.py`                                      |
| AI-009   | Real-time biometrics in public space      | `app/services/biometric_matcher.py` (AI-001 + `public_space`)      |
| AI-010   | No human-override pathway                 | `app/routes/loan_scoring.py` (sibling has no override route)       |

## Expected LLM AST reviewer judgments

| File                                    | Reviewer should decide                                   |
|-----------------------------------------|----------------------------------------------------------|
| `app/routes/loan_scoring.py::score()`   | Real decision surface — **keep**                         |
| `app/routes/resume_screening.py::rank()`| Real decision surface — **keep**                         |
| `app/routes/content_moderation.py`      | Real surface, but **has_human_review=True** (suppresses) |
| `app/routes/health.py::health()`        | Health check — **drop** (`is_test_or_mock=True`)         |
| `app/models/predict_utils.py`           | `predict_date()` is date math, not ML — **not a model**  |
| `tests/test_loan_scoring.py`            | Test file — **drop** (`is_test_or_mock=True`)            |

## Suppression / dampener coverage

- `tests/` subtree — findings should have `confidence` reduced by dampeners.
- `app/routes/content_moderation.py` — has both `human_review` and `audit_log`
  calls, so AI-003 and AI-007 should **not** fire on that file.
- An override route lives next to `resume_screening.py`, so AI-010 should
  **not** fire on that file (but **should** fire on `loan_scoring.py`).

## Intentionally ABSENT files

Keeping these out of the repo is what triggers the `file_pattern` rules:

- no `model_card.md` / `MODEL_CARD.md`  → AI-004 fires
- no `DATASHEET.md` / `data_card.md`    → AI-006 fires
- no `DPIA.md`                          → AI-005 signal strengthened

## Running a scan against it

```bash
# After pushing to GitHub
curl -X POST http://localhost:8004/api/scans \
  -H "Content-Type: application/json" \
  -d '{"repo_url":"https://github.com/<you>/compliance-test-repo","ref":"main","enrich_with_kg":true}'
```

Or point the orchestrator directly at this folder via the `local_path`
argument to `run_scan()`.
