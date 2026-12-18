"""Тесты анализатора текста."""

from textcli.analyzers import TextAnalyzer, upper, replace, add_prefix

def test_analyzer_upper():
    analyzer = TextAnalyzer("привет")

    result = analyzer(upper)

    assert result == "ПРИВЕТ"

def test_analyzer_replace():
    analyzer = TextAnalyzer("ПРИВЕТ, МИР!")

    result = analyzer(replace)

    assert result == "ЗДРАВСТВУЙ, МИР!"

def test_analyzer_add_prefix():
    analyzer = TextAnalyzer("Привет")

    result = analyzer(add_prefix)

    assert result == "Текст: Привет"

def test_analyzer_len():
    analyzer = TextAnalyzer("Привет")

    assert len(analyzer) == 6

def test_analyzer_history():
    analyzer = TextAnalyzer("привет")

    analyzer(upper)
    analyzer(add_prefix)

    assert analyzer.history() == ["upper", "add_prefix"]

def test_analyzer_str():
    analyzer = TextAnalyzer("А" * 60)

    assert len(str(analyzer)) == 50