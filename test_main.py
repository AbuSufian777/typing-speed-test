import unittest

from main import calculate_accuracy, calculate_net_wpm, calculate_wpm


class TypingSpeedTest(unittest.TestCase):
    def test_wpm(self):
        self.assertEqual(calculate_wpm("one two three four", 30), 8)

    def test_wpm_zero_time(self):
        self.assertEqual(calculate_wpm("one two", 0), 120)

    def test_wpm_not_a_number_time(self):
        self.assertEqual(calculate_wpm("one two", float("nan")), 0.0)
        self.assertEqual(calculate_wpm("one two", float("inf")), 0.0)

    def test_net_wpm_counts_only_correct_words(self):
        self.assertEqual(calculate_net_wpm("one two three four", "one too three four", 30), 6)

    def test_net_wpm_extra_words_do_not_count(self):
        self.assertEqual(calculate_net_wpm("one two", "one two three four", 30), 4)

    def test_accuracy_exact(self):
        self.assertEqual(calculate_accuracy("hello world", "hello world"), 100)

    def test_accuracy_extra_characters_lower_score(self):
        self.assertLess(calculate_accuracy("hello", "hello extra"), 100)

    def test_negative_time(self):
        self.assertEqual(calculate_wpm("one two", -5), 0.0)
        self.assertEqual(calculate_net_wpm("one two", "one two", -5), 0.0)

    def test_tiny_time_does_not_overflow(self):
        self.assertEqual(calculate_wpm("one two", 1e-308), 0.0)

    def test_bool_time_is_not_one_second(self):
        self.assertEqual(calculate_wpm("one two", True), 0.0)
        self.assertEqual(calculate_net_wpm("one two", "one two", True), 0.0)

    def test_accuracy_empty_typed(self):
        self.assertEqual(calculate_accuracy("hello", ""), 0)


if __name__ == "__main__":
    unittest.main()
