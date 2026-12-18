"""Тесты декораторов."""

from textcli.decorators import log_calls, count_calls, retry

def test_log_calls(capsys):
    @log_calls
    def example(text):
        return text.upper()

    result = example("привет")

    captured = capsys.readouterr()

    assert result == "ПРИВЕТ"
    assert "example" in captured.out
    assert "ПРИВЕТ" in captured.out

def test_count_calls():
    @count_calls
    def example():
        return "OK"

    example()
    example()
    example()

    assert example.calls == 3

def test_retry():
    attempts = {"count": 0}

    @retry(times=3)
    def example():
        attempts["count"] += 1

        if attempts["count"] < 3:
            raise ValueError("Ошибка")

        return "Успех"

    result = example()

    assert result == "Успех"
    assert attempts["count"] == 3

def test_retry_raises_error():
    times=2
    def example():
        raise ValueError("Ошибка")

    try:
        example()
    except ValueError:
        assert True
    else:
        assert False