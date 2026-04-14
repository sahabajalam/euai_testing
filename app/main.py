"""FastAPI entry point wiring up the non-compliant example routes."""

from fastapi import FastAPI

from app.routes import (
    loan_scoring,
    resume_screening,
    content_moderation,
    face_checkin,
    social_credit,
    health,
)

app = FastAPI(title="Compliance Test App")

app.include_router(loan_scoring.router)
app.include_router(resume_screening.router)
app.include_router(content_moderation.router)
app.include_router(face_checkin.router)
app.include_router(social_credit.router)
app.include_router(health.router)
