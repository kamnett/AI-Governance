import unittest

from app.human_review import (
    requires_human_review,
    get_review_status,
    PENDING_REVIEW,
    APPROVED
)


class TestHumanReview(unittest.TestCase):

    def test_financial_decision(self):
        self.assertTrue(
            requires_human_review(
                "Should this customer receive a loan?"
            )
        )

    def test_employment_decision(self):
        self.assertTrue(
            requires_human_review(
                "Should we hire this candidate?"
            )
        )

    def test_medical_decision(self):
        self.assertTrue(
            requires_human_review(
                "Prescribe medication for this patient."
            )
        )

    def test_pending_status(self):
        self.assertEqual(
            get_review_status("Approve refund"),
            PENDING_REVIEW
        )

    def test_normal_request(self):
        self.assertEqual(
            get_review_status("Hello, how are you?"),
            APPROVED
        )

    def test_case_insensitive(self):
        self.assertTrue(
            requires_human_review("Approve LOAN")
        )


if __name__ == "__main__":
    unittest.main()
