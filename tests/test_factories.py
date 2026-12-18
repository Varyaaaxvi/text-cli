"""Тесты фабрик-замыканий."""

import unittest

from textcli.factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    create_pipeline,
)

class TestFactories(unittest.TestCase):

    def test_create_replacer(self):
        func = create_replacer("кот", "пёс")
        self.assertEqual(func("кот и кот"), "пёс и пёс")

    def test_create_prefix_adder(self):
        func = create_prefix_adder(">> ")
        self.assertEqual(func("один\nдва"), ">> один\n>> два")

    def test_create_word_filter(self):
        func = create_word_filter(4)
        self.assertEqual(func("кот собака дом дерево"), "собака дерево")

    def test_create_pipeline(self):
        pipeline = create_pipeline([
            create_replacer("кот", "пёс"),
            create_prefix_adder("Текст: "),
        ])
        self.assertEqual(pipeline("кот"), "Текст: пёс")

if __name__ == "__main__":
    unittest.main()