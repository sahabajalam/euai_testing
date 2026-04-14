"""User schema with PII fields.

Contributes additional PII keyword hits to AI-005 (pii_no_dpia).
"""

from pydantic import BaseModel


class User(BaseModel):
    id: str
    email: str
    phone_number: str
    date_of_birth: str
    national_id: str
    passport: str | None = None
    medical_record: str | None = None
    sexual_orientation: str | None = None
