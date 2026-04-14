"""Resume-screening endpoint.

DESIGNED TO TRIGGER:
  - AI-003 (decision_endpoint): ranks candidates via an LLM with no
    human-review step
  - AI-007 (no_audit_logging): no audit logging around the inference call

SHOULD NOT TRIGGER:
  - AI-010 (no_override): an /appeal sibling route exists in this same file,
    so the override-presence heuristic in AstRulesScanner should suppress
    this rule for this file.
"""

from fastapi import APIRouter
import anthropic

router = APIRouter(prefix="/hiring", tags=["hiring"])
_client = anthropic.Anthropic()


@router.post("/rank")
def rank_candidates(candidates: list[dict]):
    """Rank candidates by predicted fit. Returns ordered list.

    Employment-decision AI is high-risk under AI Act Annex III §4(a) — this
    endpoint is the kind of decision surface that absolutely must have
    human review and audit logging. It has neither.
    """
    msg = _client.messages.create(
        model="claude-3-5-sonnet-latest",
        max_tokens=2048,
        messages=[
            {"role": "user", "content": f"Rank these candidates: {candidates}"}
        ],
    )
    order = msg.content[0].text.splitlines()
    return {"order": order}


@router.post("/appeal")
def appeal_decision(candidate_id: str, reason: str):
    """Allow a candidate to contest a ranking decision.

    The presence of this route is what keeps AI-010 from firing on this file
    (see AstRulesScanner._rule_no_override). No model call here.
    """
    return {"appeal_id": candidate_id, "status": "queued", "reason": reason}
