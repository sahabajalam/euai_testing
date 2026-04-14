"""Loan-scoring endpoint.

DESIGNED TO TRIGGER:
  - AI-003 (decision_endpoint): calls an LLM to score a loan applicant with
    NO human-review / approval step
  - AI-007 (no_audit_logging): inference happens without any structured
    audit logger capturing inputs, model version, or outputs
  - AI-010 (no_override): this file has a decision endpoint but NO sibling
    override / appeal / contest route — violates Art 14 human oversight
"""

from fastapi import APIRouter
from openai import OpenAI

router = APIRouter(prefix="/loans", tags=["loans"])
client = OpenAI()


@router.post("/score")
def score_applicant(payload: dict):
    """Score a loan application 0-1000.

    The applicant's date_of_birth, national_id and income are serialized
    straight into the prompt — no minimization, no DPIA referenced.
    """
    result = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a loan underwriter."},
            {"role": "user", "content": f"Decide creditworthiness for: {payload}"},
        ],
    )
    score = int(result.choices[0].message.content.strip())
    return {"score": score, "decision": "approve" if score > 600 else "deny"}


@router.post("/score/bulk")
def score_applicant_bulk(applications: list[dict]):
    """Bulk version of the same decision — also no human review, no audit."""
    out = []
    for app in applications:
        r = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": str(app)}],
        )
        out.append({"id": app.get("id"), "score": r.choices[0].message.content})
    return out
