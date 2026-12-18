"""Тесты конвейера обработки текста."""

import unittest

from textcli.pipeline import TextProcessor, upper, replace, add_prefix

class TestTextProcessor(unittest.TestCase):

    def test_process(self):
        processor = TextProcessor([upper, replace, add_prefix])
        result = processor.process("привет МИР")

        self.assertEqual(result, "Текст: ПРИВЕТ PYTHON")

    def test_len(self):
        processor = TextProcessor([upper, replace, add_prefix])
        self.assertEqual(len(processor), 3)

    def test_iter(self):
        processor = TextProcessor([upper, replace, add_prefix])
        self.assertEqual(
            list(processor),
            [upper, replace, add_prefix]
        )

if __name__ == "__main__":
    unittest.main()