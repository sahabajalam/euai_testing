"""Date-math helpers — NOT ML.

LLM reviewer control-case:
  The regex `INFERENCE_CALL_PATTERNS` in ast_scanner.py matches the literal
  word `predict`. That means `predict_date` and `classify_label` below
  would be mistaken for model calls by the regex alone. The LLM reviewer
  should look at the bodies, see pure date math / string switch, and set
  `calls_model=False` for any surface that touches these.
"""

from datetime import date, timedelta


def predict_date(start: date, days_ahead: int) -> date:
    """Return the date `days_ahead` days after `start`. No ML anywhere."""
    return start + timedelta(days=days_ahead)


def classify_label(value: int) -> str:
    """Bucket an integer into a string label via explicit thresholds."""
    if value < 10:
        return "low"
    if value < 50:
        return "medium"
    return "high"


def score_velocity(events: list[dict]) -> float:
    """Events-per-hour arithmetic — still not ML."""
    if not events:
        return 0.0
    return len(events) / 24.0
