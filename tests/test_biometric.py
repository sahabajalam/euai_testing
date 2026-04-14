"""Tests for the biometric matcher.

EXPECTED:
  The `face_recognition` import in this file SHOULD still trigger AI-001
  (the import scanner is not LLM-gated), but the AI-001 dampener
  `file_matches: (^|/)(tests?|spec|examples?|docs?)/` cuts confidence to
  0.4x. AI-009 likewise dampens by 0.5x in tests. So this is the
  test-of-the-dampener-arithmetic case.
"""

import face_recognition  # noqa: F401

from app.services.biometric_matcher import match_face


def test_match_face_no_known_returns_false():
    assert match_face([0.0, 0.0, 0.0], user_id="absent") is False
