"""Точка входа в приложение."""

import argparse
import logging
from pathlib import Path

from textcli import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    TextProcessor,
)
from textcli.logging_config import setup_logging

BASE_DIR = Path(__file__).resolve().parent

def read_text(file_path: Path) -> str:
    """Читает текст из файла."""
    return file_path.read_text(encoding="utf-8")

def write_text(file_path: Path, text: str) -> None:
    """Записывает результат в файл."""
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(text, encoding="utf-8")

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Программа для обработки текстовых файлов."
    )

    parser.add_argument("input", help="Входной TXT-файл")
    parser.add_argument("-o", "--output", default="data/output.txt")
    parser.add_argument("--old", default="ПРИВЕТ")
    parser.add_argument("--new", default="ЗДРАВСТВУЙ")
    parser.add_argument("--prefix", default="Текст: ")
    parser.add_argument("--min-length", type=int, default=1)

    args = parser.parse_args()

    setup_logging(BASE_DIR / "data" / "app.log")

    try:
        input_path = Path(args.input)
        if not input_path.is_absolute():
            input_path = BASE_DIR / input_path

        output_path = Path(args.output)
        if not output_path.is_absolute():
            output_path = BASE_DIR / output_path

        if not input_path.is_file():
            raise FileNotFoundError(
                f"Входной файл не найден: {input_path}"
            )

        text = read_text(input_path)

        functions = [
            create_replacer(args.old, args.new),
            create_prefix_adder(args.prefix),
            create_word_filter(args.min_length),
        ]

        processor = TextProcessor(functions)
        result = processor.process(text)

        write_text(output_path, result)

        logging.info("Обработка файла завершена успешно.")
        print(f"\nРезультат сохранён в: {output_path}")

        return 0

    except FileNotFoundError as error:
        logging.error("%s", error)
        print(f"Ошибка: {error}")
        return 2

    except PermissionError as error:
        logging.error("%s", error)
        print(f"Ошибка доступа: {error}")
        return 3

    except (UnicodeError, OSError, ValueError) as error:
        logging.exception("Ошибка обработки файла")
        print(f"Ошибка обработки: {error}")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())