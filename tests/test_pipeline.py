"""Тесты конвейера обработки текста."""

from textcli.pipeline import TextProcessor, upper, replace, add_prefix

def test_processor():
    processor = TextProcessor([upper, replace, add_prefix])

    result = processor.process("привет, мир")

    assert result == "Текст: ПРИВЕТ, PYTHON"

def test_processor_len():
    processor = TextProcessor([upper, replace, add_prefix])

    assert len(processor) == 3

def test_processor_iter():
    processor = TextProcessor([upper, replace, add_prefix])

    functions = list(processor)

    assert functions == [upper, replace, add_prefix]

def test_empty_processor():
    processor = TextProcessor([])

    assert processor.process("Привет") == "Привет"
    assert len(processor) == 0