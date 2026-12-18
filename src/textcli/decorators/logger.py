from functools import wraps

def logger(func):
    func
    def wrapper(*args, **kwargs):
        print(f"Вызвана функция: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Результат: {result}")
        return result

    return wrapper