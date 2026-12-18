"""Фабрики-замыкания для преобразования текста."""

from collections.abc import Callable

TextFunction = Callable[[str], str]

def create_replacer(old: str, new: str) -> TextFunction:
    """Создаёт функцию замены одной подстроки на другую."""

    def replacer(text: str) -> str:
        return text.replace(old, new)

    return replacer

def create_prefix_adder(prefix: str) -> TextFunction:
    """Создаёт функцию добавления префикса к каждой строке."""

    def add_prefix(text: str) -> str:
        return "\n".join(prefix + line for line in text.splitlines())

    return add_prefix

def create_word_filter(min_length: int) -> TextFunction:
    """Создаёт функцию фильтрации слов по длине."""

    def word_filter(text: str) -> str:
        return " ".join(
            word for word in text.split()
            if len(word) >= min_length
        )

    return word_filter

def create_pipeline(funcs: list[TextFunction]) -> TextFunction:
    """Создаёт функцию последовательного применения преобразований."""

    def pipeline(text: str) -> str:
        for func in funcs:
            text = func(text)
        return text

    return pipeline