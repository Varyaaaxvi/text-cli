"""Настройка логирования приложения."""

import logging
from pathlib import Path

def setup_logging(log_path: Path) -> None:
    """Настраивает запись логов в файл."""

    log_path.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=log_path,
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        encoding="utf-8",
        force=True,
    )