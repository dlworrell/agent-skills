import unittest

from slug import slugify


class SlugTest(unittest.TestCase):
    def test_words_are_joined(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_outer_dashes_are_trimmed(self):
        self.assertEqual(slugify("  Hello, World! "), "hello-world")


if __name__ == "__main__":
    unittest.main()
