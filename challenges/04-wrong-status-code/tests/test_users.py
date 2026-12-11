import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from users import ValidationError, create_user, status_for_error


class UserStatusTests(unittest.TestCase):
    def test_missing_email_is_a_client_error(self):
        response = create_user({})

        self.assertEqual(response["status"], 400)
        self.assertEqual(response["body"]["error"], "email is required")

    def test_valid_user_is_created(self):
        response = create_user({"email": "ada@example.com"})

        self.assertEqual(response["status"], 201)
        self.assertEqual(response["body"], {"email": "ada@example.com"})

    def test_unexpected_error_stays_a_server_error(self):
        self.assertEqual(status_for_error(RuntimeError("database offline")), 500)
        self.assertEqual(status_for_error(ValidationError("bad input")), 400)


if __name__ == "__main__":
    unittest.main()
