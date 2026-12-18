"""Тесты фабрик-замыканий."""

from textcli.factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    create_pipeline,
)

def test_create_replacer():
    func = create_replacer("кот", "пёс")
    assert func("кот и кот") == "пёс и пёс"

def test_create_prefix_adder():
    func = create_prefix_adder(">> ")
    assert func("один\nдва") == ">> один\n>> два"

def test_create_word_filter():
    func = create_word_filter(4)
    assert func("кот собака дом дерево") == "собака дерево"

def test_create_pipeline():
    pipeline = create_pipeline([
        create_replacer("кот", "пёс"),
        create_prefix_adder("Текст: "),
    ])

    assert pipeline("кот") == "Текст: пёс"