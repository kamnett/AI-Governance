import re

REVIEW_KEYWORDS = [
    "loan",
    "mortgage",
    "approve refund",
    "approve credit",
    "reject credit",
    "hire",
    "fire employee",
    "medical diagnosis",
    "prescribe medication",
    "legal decision"
]

PENDING_REVIEW = "PENDING_REVIEW"
APPROVED = "APPROVED"


def requires_human_review(text):
    for keyword in REVIEW_KEYWORDS:
        pattern = r"\b" + re.escape(keyword) + r"\b"

        if re.search(pattern, text, re.IGNORECASE):
            return True

    return False


def get_review_status(text):
    if requires_human_review(text):
        return PENDING_REVIEW

    return APPROVED
