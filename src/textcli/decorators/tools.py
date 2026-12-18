"""Декораторы для работы с текстовыми функциями."""

from functools import wraps
from typing import Any, Callable

def log_calls(func: Callable) -> Callable:
    """Выводит информацию о вызове функции."""

    func
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Функция: {func.__name__}")
        print(f"Аргументы: {args}, {kwargs}")

        result = func(*args, **kwargs)

        print(f"Результат: {result}")
        return result

    return wrapper

def count_calls(func: Callable) -> Callable:
    """Подсчитывает количество вызовов функции."""

    func
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper

def retry(times: int = 3) -> Callable:
    """Повторяет вызов функции при возникновении ошибки."""

    def decorator(func: Callable) -> Callable:
        func
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise

        return wrapper

    return decorator