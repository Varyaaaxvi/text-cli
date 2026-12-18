"""Тесты декораторов."""

import unittest

from textcli.decorators import log_calls, count_calls, retry

class TestDecorators(unittest.TestCase):

    def test_log_calls(self):
        @log_calls
        def example():
            return "Успех"

        self.assertEqual(example(), "Успех")

    def test_count_calls(self):
        @count_calls
        def example():
            return "Успех"

        example()
        example()

        self.assertEqual(example.calls, 2)

    def test_retry(self):
        attempts = {"count": 0}

        @retry(times=3)
        def example():
            attempts["count"] += 1

            if attempts["count"] < 3:
                raise ValueError("Ошибка")

            return "Успех"

        self.assertEqual(example(), "Успех")
        self.assertEqual(attempts["count"], 3)

if __name__ == "__main__":
    unittest.main()