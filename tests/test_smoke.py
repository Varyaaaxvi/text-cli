import unittest

import textcli

class TestSmoke(unittest.TestCase):

    def test_package_version(self):
        self.assertEqual(textcli.__version__, "1.0.0")

    def test_public_api(self):
        self.assertTrue(callable(textcli.create_replacer))
        self.assertTrue(callable(textcli.TextAnalyzer))
        self.assertTrue(callable(textcli.TextProcessor))

if __name__ == "__main__":
    unittest.main()