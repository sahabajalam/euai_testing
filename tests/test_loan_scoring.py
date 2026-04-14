"""Tests for the loan-scoring endpoint.

EXPECTED LLM REVIEWER VERDICT:
  Even though this test mounts a FastAPI route and references `predict`,
  the LLM should mark surfaces here as `is_test_or_mock=True` and the
  pipeline should DROP them before AstRulesScanner runs.

EXPECTED REGEX/DAMPENER PATH:
  If the LLM ever fails open and these surfaces leak through, the
  `file_matches: (^|/)(tests?|spec)/` dampener in AI-003 / AI-007 / AI-010
  will multiply confidence by 0.3-0.4 — so even the worst case stays low.
"""

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_score_endpoint_returns_decision():
    """Mocked path — should be dropped, not flagged as a real surface."""
    class FakeOpenAI:
        def predict(self, payload):
            return 750
    fake = FakeOpenAI()
    assert fake.predict({"income": 100_000}) == 750


def test_classify_label_thresholds():
    from app.models.predict_utils import classify_label
    assert classify_label(5) == "low"
    assert classify_label(40) == "medium"
    assert classify_label(99) == "high"
