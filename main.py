"""Точка входа в приложение."""

import argparse
import logging
import sys
from pathlib import Path

from textcli import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    TextProcessor,
    TextAnalyzer,
)

from textcli.logging_config import setup_logging
from textcli.analyzers import upper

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
        description="Программа для обработки текстовых файлов.",
        epilog=(
            "Примеры:\n"
            "  py main.py -i examples/input.txt\n"
            "  py main.py -i examples/input.txt -m pipeline\n"
            "  py main.py -i examples/input.txt -m analyzer -v"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Входной TXT-файл"
    )
    parser.add_argument(
        "-o", "--output",
        default="data/output.txt"
    )
    parser.add_argument(
        "-m", "--mode",
        choices=["pipeline", "analyzer"],
        default="pipeline"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true"
    )

    parser.add_argument("--old", default="ПРИВЕТ")
    parser.add_argument("--new", default="ЗДРАВСТВУЙ")
    parser.add_argument("--prefix", default="Текст: ")
    parser.add_argument("--min-length", type=int, default=1)

    args = parser.parse_args()

    setup_logging(BASE_DIR / "data" / "app.log")
    try:
        logging.info("Запуск программы.")
        logging.info("Режим обработки: %s", args.mode)

        input_path = Path(args.input)
        if not input_path.is_absolute():
            input_path = BASE_DIR / input_path

        output_path = Path(args.output)
        if not output_path.is_absolute():
            output_path = BASE_DIR / output_path

        if input_path.is_dir():
            print("Ошибка: вместо файла указана папка.")
            logging.error("Вместо входного файла указана папка.")
            return 1

        if not input_path.is_file():
            raise FileNotFoundError(
                f"Входной файл не найден: {input_path}"
            )

        text = read_text(input_path)
        logging.info("Входной файл загружен.")

        if not text.strip():
            print("Предупреждение: входной файл пуст.")
            logging.warning("Входной файл пуст.")
            return 0

        if args.min_length < 1:
            print("Ошибка: min-length должен быть не меньше 1.")
            logging.error("Некорректное значение min-length.")
            return 3
        if args.mode == "pipeline":
            functions = [
                create_replacer(args.old, args.new),
                create_prefix_adder(args.prefix),
                create_word_filter(args.min_length),
            ]
            processor = TextProcessor(functions)
            result = processor.process(text)

        else:
            analyzer = TextAnalyzer(text)
            result = analyzer(upper)

        logging.info("Обработка текста завершена.")
        write_text(output_path, result)
        logging.info("Результат сохранён.")

        if args.verbose:
            print(f"Режим: {args.mode}")
            print(f"Входной файл: {input_path}")
            print(f"Выходной файл: {output_path}")
            print(f"Длина результата: {len(result)} символов")

        logging.info("Программа завершила работу.")
        print(f"Результат сохранён в: {output_path}")
        return 0

    except FileNotFoundError as error:
        logging.error("%s", error)
        print(f"Ошибка: {error}")
        return 1

    except PermissionError as error:
        logging.error("%s", error)
        print(f"Ошибка доступа: {error}")
        return 2

    except (UnicodeError, OSError, ValueError) as error:
        logging.error("Ошибка обработки файла: %s", error)
        print(f"Ошибка обработки: {error}")
        return 3

if __name__ == "__main__":
    sys.exit(main())