import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from app.audit_logger import log_event


class TestAuditLogging(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.log_file = Path(self.temp_dir.name) / "audit.log"

    def test_log_created(self):
        log_event("USER_REQUEST_RECEIVED", "test-001", self.log_file)
        self.assertTrue(self.log_file.exists())

    def test_timestamp(self):
        log_event("PII_MASKED", "test-001", self.log_file)

        event = json.loads(self.log_file.read_text())

        self.assertIn("timestamp", event)

    def test_required_events(self):
        events = [
            "USER_REQUEST_RECEIVED",
            "PII_MASKED",
            "HUMAN_REVIEW_REQUESTED",
            "AI_RESPONSE_GENERATED",
            "GOVERNANCE_CONTROL_TRIGGERED"
        ]

        for event in events:
            log_event(event, "test-001", self.log_file)

        records = [
            json.loads(line)
            for line in self.log_file.read_text().splitlines()
        ]

        self.assertEqual(
            [record["event_type"] for record in records],
            events
        )

    def test_request_id(self):
        log_event("USER_REQUEST_RECEIVED", "test-001", self.log_file)

        event = json.loads(self.log_file.read_text())

        self.assertEqual(event["request_id"], "test-001")

    def test_no_unnecessary_data_fields(self):
        log_event("PII_MASKED", "test-001", self.log_file)

        event = json.loads(self.log_file.read_text())

        self.assertEqual(
            set(event),
            {"timestamp", "event_type", "request_id"}
        )

    def test_unknown_event(self):
        with self.assertRaises(ValueError):
            log_event("UNKNOWN_EVENT", "test-001", self.log_file)


if __name__ == "__main__":
    unittest.main()
