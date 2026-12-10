import json
from datetime import datetime, timezone
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parents[1] / "logs" / "audit.log"

ALLOWED_EVENTS = {
    "USER_REQUEST_RECEIVED",
    "PII_MASKED",
    "HUMAN_REVIEW_REQUESTED",
    "AI_RESPONSE_GENERATED",
    "GOVERNANCE_CONTROL_TRIGGERED",
    "AI_RESPONSE_FAILED"
}


def log_event(event_type, request_id, log_file=None):
    if event_type not in ALLOWED_EVENTS:
        raise ValueError("Unknown audit event")

    path = Path(log_file) if log_file else LOG_FILE
    path.parent.mkdir(parents=True, exist_ok=True)

    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type,
        "request_id": request_id
    }

    with path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(event) + "\n")
