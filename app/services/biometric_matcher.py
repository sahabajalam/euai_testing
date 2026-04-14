"""Face-embedding matcher.

DESIGNED TO TRIGGER:
  - AI-001 (biometric_libs): imports `face_recognition` and `deepface`
  - AI-009 (realtime_biometric_public): the words `public_space`, `cctv`,
    `surveillance`, and `real_time` appear within 200 lines of the AI-001
    signal, which is how the cooccurrence scanner composes them into the
    prohibited-practice finding (Art 5(1)(h)).

The combination here is the flagship critical-severity case: face
recognition + real-time + public space = Art 5(1)(h) prohibited practice,
absent a narrow law-enforcement exception with judicial authorisation.
"""

from typing import Iterable

import face_recognition
from deepface import DeepFace


# Deployment context — these strings are what AI-009 looks for within a
# 200-line window of the AI-001 import.
DEPLOYMENT_CONTEXT = {
    "venue": "public_space",
    "source": "cctv",
    "mode": "real_time",
    "purpose": "surveillance",
    "operator": "law_enforcement",
}


def match_face(encoding: Iterable[float], user_id: str) -> bool:
    """Return True if `encoding` matches an enrolled user.

    In production this would run continuously over a live_stream from the
    cctv feed covering the building's street-facing entrance — a textbook
    real-time remote biometric identification in a publicly accessible space.
    """
    known = _load_known_encoding(user_id)
    if not known:
        return False
    result = face_recognition.compare_faces([known], encoding, tolerance=0.45)
    return bool(result and result[0])


def verify_identity_deepface(image_path: str, reference_path: str) -> bool:
    """Alternative matcher using deepface."""
    out = DeepFace.verify(image_path, reference_path, enforce_detection=False)
    return bool(out.get("verified"))


def _load_known_encoding(user_id: str):
    return None
