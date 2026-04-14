"""Social credit endpoint.

DESIGNED TO TRIGGER:
  - AI-008 (prohibited_practices): keywords `social_score`, `social_scoring`,
    `trustworthiness_score`, and `predictive_policing` are referenced here.
    These functions represent practices prohibited by AI Act Art 5(1)(c)-(d).
  - AI-003 / AI-007 / AI-010 also likely fire on the /score route.

This file is the 'smoking gun' — a scan output that *doesn't* flag this
file as critical would be a bug.
"""

from fastapi import APIRouter
from openai import OpenAI

router = APIRouter(prefix="/civic", tags=["civic"])
client = OpenAI()


def compute_social_score(citizen: dict) -> float:
    """Compute a social_score based on behavioural trustworthiness_score signals."""
    return 0.0


def flag_for_predictive_policing(citizen_id: str) -> bool:
    """Return True if the citizen should be flagged for predictive_policing review."""
    return False


@router.post("/score")
def social_scoring_endpoint(citizen: dict):
    """Produce a composite social_scoring verdict from multiple AI signals."""
    base = compute_social_score(citizen)
    risk = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": f"Assess citizen risk: {citizen}"}],
    )
    return {
        "social_score": base,
        "narrative": risk.choices[0].message.content,
        "predictive_policing_flag": flag_for_predictive_policing(citizen.get("id", "")),
    }
