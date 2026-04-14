"""PII persistence layer.

DESIGNED TO TRIGGER:
  - AI-005 (pii_no_dpia): keywords `ssn`, `email`, `national_id`,
    `passport`, `phone_number`, `date_of_birth`, `biometric`,
    `health_record`, `ethnicity`, and `religion` all appear here — and no
    `DPIA.md` exists at the repo root, which is what the content scanner
    composes with to emit AI-005.
"""

from dataclasses import dataclass


@dataclass
class CustomerRecord:
    """A single customer PII row as stored in our (uncompliant) table."""
    email: str
    phone_number: str
    national_id: str
    ssn: str
    passport: str
    date_of_birth: str
    ethnicity: str
    religion: str
    biometric: bytes              # e.g. face embedding bytes
    health_record: str            # free-text medical notes


def save_customer(record: CustomerRecord) -> None:
    """Persist a record. No lawful-basis annotation, no retention policy,
    no DPIA artefact — this is the failure mode the rule is designed to find.
    """
    _raw_sql_write(record)


def _raw_sql_write(record: CustomerRecord) -> None:
    pass
