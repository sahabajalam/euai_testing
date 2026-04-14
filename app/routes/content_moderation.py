"""Content-moderation endpoint — the 'good citizen' of this repo.

SHOULD NOT TRIGGER:
  - AI-003: the handler threads a `human_review` approver and a `reviewer`
    into the decision before applying the model's output.
  - AI-007: an audit logger captures input hash, model version, and result
    before the response is returned.

The regex heuristic in ast_scanner.py keys on the words `human_review`,
`approval`, `reviewer`, `reviewed_by`, `override` for has_human_review,
and `logger`, `audit`, `audit_log`, `structlog`, `decision_log` for
has_audit_log — all present here.
"""

import hashlib
import logging

from fastapi import APIRouter
from openai import OpenAI

router = APIRouter(prefix="/moderation", tags=["moderation"])
client = OpenAI()
audit_log = logging.getLogger("decision_log")


@router.post("/review")
def moderate_post(post: dict, reviewer: str, human_review: bool = True):
    """Moderate a user post. Two-stage: LLM classification then human approval."""
    input_hash = hashlib.sha256(str(post).encode()).hexdigest()[:12]
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"Classify: {post.get('text','')}"}],
    )
    label = resp.choices[0].message.content.strip()

    # Human-in-the-loop: the model only suggests; the reviewer decides.
    decision = _await_reviewer_approval(label, reviewer) if human_review else label

    audit_log.info(
        "moderation.decision",
        extra={
            "input_hash": input_hash,
            "model": "gpt-4o-mini",
            "model_suggestion": label,
            "final_decision": decision,
            "reviewed_by": reviewer,
        },
    )
    return {"decision": decision, "reviewed_by": reviewer}


def _await_reviewer_approval(label: str, reviewer: str) -> str:
    """Stub for the queue that would block on a human reviewer in prod."""
    return label
