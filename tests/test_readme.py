import unittest


class TestReadme(unittest.TestCase):
    def test_no_duplicate_release(self):
        with open("README.md", "r", encoding="utf-8") as f:
            content = f.read()
        self.assertNotIn("release release", content)


