import unittest

from main import calculate_accuracy, calculate_wpm


class TypingSpeedTest(unittest.TestCase):
    def test_wpm(self):
        self.assertEqual(calculate_wpm("one two three four", 30), 8)

    def test_wpm_zero_time(self):
        self.assertEqual(calculate_wpm("one two", 0), 120)

    def test_accuracy_exact(self):
        self.assertEqual(calculate_accuracy("hello world", "hello world"), 100)

    def test_accuracy_extra_characters_lower_score(self):
        self.assertLess(calculate_accuracy("hello", "hello extra"), 100)

    def test_accuracy_empty_typed(self):
        self.assertEqual(calculate_accuracy("hello", ""), 0)


if __name__ == "__main__":
    unittest.main()
