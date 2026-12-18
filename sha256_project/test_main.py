import unittest
from main import get_sha256_hash


class TestSha256Hash(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(
            get_sha256_hash(""),
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        )

    def test_ascii_text(self):
        self.assertEqual(
            get_sha256_hash("hello"),
            "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
        )

    def test_ukrainian_text(self):
        self.assertEqual(
            get_sha256_hash("Привіт"),
            "837502b0862e397a065789166a35f9c27be2e3032b0024064a171f787e883180",
        )


if __name__ == "__main__":
    unittest.main()
