"""Класс для последовательной обработки текста."""

from collections.abc import Callable, Iterator

class TextProcessor:
    """Последовательно применяет функции к тексту."""

    def __init__(self, funcs: list[Callable[[str], str]]) -> None:
        self.funcs = funcs

    def process(self, text: str) -> str:
        """Применяет все функции по очереди."""
        for func in self.funcs:
            text = func(text)
            print(f"Результат {func.__name__}: {text}")

        return text

    def __len__(self) -> int:
        """Возвращает количество функций."""
        return len(self.funcs)

    def __iter__(self) -> Iterator[Callable[[str], str]]:
        """Возвращает итератор функций."""
        return iter(self.funcs)

def upper(text: str) -> str:
    """Преобразует текст в верхний регистр."""
    return text.upper()

def replace(text: str) -> str:
    """Заменяет МИР на PYTHON."""
    return text.replace("МИР", "PYTHON")

def add_prefix(text: str) -> str:
    """Добавляет префикс Текст:."""
    return "Текст: " + text