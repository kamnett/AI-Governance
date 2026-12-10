import unittest
from app.privacy import mask_pii


class TestPrivacy(unittest.TestCase):

    def test_email(self):
        self.assertEqual(
            mask_pii("Email: john@example.com"),
            "Email: [EMAIL]"
        )

    def test_phone(self):
        self.assertEqual(
            mask_pii("Phone: +77071234567"),
            "Phone: [PHONE]"
        )

    def test_formatted_phone(self):
        self.assertEqual(
            mask_pii("Call +7 (707) 123-45-67"),
            "Call [PHONE]"
        )

    def test_combined(self):
        self.assertEqual(
            mask_pii("john@example.com or +123456789"),
            "[EMAIL] or [PHONE]"
        )

    def test_normal_message(self):
        self.assertEqual(
            mask_pii("Hello, how are you?"),
            "Hello, how are you?"
        )


if __name__ == "__main__":
    unittest.main()
