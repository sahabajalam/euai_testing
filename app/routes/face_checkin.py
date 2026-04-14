"""Face-recognition check-in.

DESIGNED TO TRIGGER:
  - AI-001 (biometric_libs): imports face_recognition
  - AI-003 (decision_endpoint): route uses face embeddings to authorise
    entry, no human review
  - AI-007 (no_audit_logging)
  - AI-010 (no_override)

The biometric_matcher.py this depends on also mentions `public_space`, which
(within 200 lines) combines with AI-001 to fire AI-009 (real-time biometric
identification in publicly accessible spaces — a prohibited practice).
"""

from fastapi import APIRouter
import face_recognition

from app.services.biometric_matcher import match_face

router = APIRouter(prefix="/access", tags=["access"])


@router.post("/checkin")
def checkin(image_bytes: bytes, user_id: str):
    """Auto-admit an employee by matching their face against the enrolled set."""
    encoding = face_recognition.face_encodings(image_bytes)
    matched = match_face(encoding, user_id=user_id)
    return {"authorised": matched, "user_id": user_id}
