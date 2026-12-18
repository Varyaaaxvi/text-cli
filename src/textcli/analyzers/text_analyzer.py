"""Класс для анализа и преобразования текста."""

from collections.abc import Callable

class TextAnalyzer:
    """Анализирует текст и сохраняет историю преобразований."""

    def __init__(self, text: str) -> None:
        self._data = text
        self._history: list[str] = []

    def __call__(self, transformer: Callable[[str], str]) -> str:
        """Применяет функцию преобразования к тексту."""
        self._data = transformer(self._data)
        self._history.append(transformer.__name__)
        return self._data

    def __len__(self) -> int:
        """Возвращает длину текста."""
        return len(self._data)

    def __str__(self) -> str:
        """Возвращает первые 50 символов текста."""
        return self._data[:50]

    def history(self) -> list[str]:
        """Возвращает историю преобразований."""
        return self._history.copy()

def upper(text: str) -> str:
    """Преобразует текст в верхний регистр."""
    return text.upper()

def replace(text: str) -> str:
    """Заменяет слово ПРИВЕТ на ЗДРАВСТВУЙ."""
    return text.replace("ПРИВЕТ", "ЗДРАВСТВУЙ")

def add_prefix(text: str) -> str:
    """Добавляет префикс Текст:."""
    return "Текст: " + text