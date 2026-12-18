"""Тесты анализатора текста."""

import unittest

from textcli.analyzers import TextAnalyzer, upper, replace, add_prefix

class TestTextAnalyzer(unittest.TestCase):

    def test_upper(self):
        self.assertEqual(upper("привет"), "ПРИВЕТ")

    def test_replace(self):
        self.assertEqual(replace("ПРИВЕТ, мир"), "ЗДРАВСТВУЙ, мир")

    def test_add_prefix(self):
        self.assertEqual(add_prefix("Привет"), "Текст: Привет")

    def test_analyzer_call(self):
        analyzer = TextAnalyzer("привет")
        self.assertEqual(analyzer(upper), "ПРИВЕТ")

    def test_analyzer_len(self):
        analyzer = TextAnalyzer("привет")
        self.assertEqual(len(analyzer), 6)

    def test_analyzer_str(self):
        analyzer = TextAnalyzer("а" * 60)
        self.assertEqual(str(analyzer), "а" * 50)

    def test_analyzer_history(self):
        analyzer = TextAnalyzer("привет")
        analyzer(upper)
        self.assertTrue(len(analyzer.history()) > 0)

if __name__ == "__main__":
    unittest.main()