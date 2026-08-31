"""Конфигурация и загрузка настроек системы."""
import json
import os
from typing import Any

import yaml


def load_config(path: str = "config.yaml") -> dict[str, Any]:
    """Загрузка конфигурации из YAML-файла.
    
    Args:
        path: Путь к файлу конфигурации.
        
    Returns:
        Словарь с конфигурацией.
        
    Raises:
        FileNotFoundError: Если файл конфигурации не найден.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"Файл конфигурации не найден: {path}")
    
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_rates(path: str = "rates.json") -> dict[str, Any]:
    """Загрузка ставок ролей из JSON-файла.
    
    Args:
        path: Путь к файлу со ставками.
        
    Returns:
        Словарь со ставками ролей.
        
    Raises:
        FileNotFoundError: Если файл со ставками не найден.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"Файл со ставками не найден: {path}")
    
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def format_rates_table(rates: dict[str, Any]) -> str:
    """Форматирование ставок в текстовую таблицу для промпта модели.
    
    Args:
        rates: Словарь со ставками (формат из load_rates).
        
    Returns:
        Строка в формате "Роль | Ставка (руб/ЧД)\n..."
    """
    lines = ["Роль | Ставка (руб/ЧД)"]
    for rate in rates.get("rates", []):
        label = rate.get("label", rate.get("role"))
        rate_rub = rate.get("rate_rub", 0)
        lines.append(f"{label} | {rate_rub}")
    return "\n".join(lines)
