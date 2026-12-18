"""Пакет для обработки текстовых данных."""

__version__ = "1.0.0"

from .factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    create_pipeline,
)

from .decorators import (
    log_calls,
    count_calls,
    retry,
)

from .analyzers import TextAnalyzer
from .pipeline import TextProcessor

__all__ = [
    "__version__",
    "create_replacer",
    "create_prefix_adder",
    "create_word_filter",
    "create_pipeline",
    "log_calls",
    "count_calls",
    "retry",
    "TextAnalyzer",
    "TextProcessor",
]