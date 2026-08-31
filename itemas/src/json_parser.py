"""Парсинг JSON-ответов от LLM модели."""
import json
import re


def parse_json_response(raw: str) -> dict | list:
    """Извлечение и парсинг JSON из сырого ответа модели.
    
    Функция обрабатывает:
    - Чистый JSON
    - JSON в markdown-обёртке (```json ... ```)
    - JSON с trailing commas перед } и ]
    
    Args:
        raw: Сырой ответ от модели.
        
    Returns:
        Распарсенный JSON (dict или list).
        
    Raises:
        ValueError: Если JSON не удаётся извлечь или распарсить.
    """
    text = raw.strip()
    
    # Удаляем markdown-обёртки ```json ... ``` или ``` ... ```
    if text.startswith("```"):
        # Находим первую открывающую скобку после ```
        match = re.search(r"```(?:json)?\s*(.*)", text, re.DOTALL)
        if match:
            text = match.group(1)
        # Удаляем закрывающие ```
        text = re.sub(r"```\s*$", "", text, flags=re.DOTALL)
    
    text = text.strip()
    
    # Ищем первый { или [
    start_brace = text.find("{")
    start_bracket = text.find("[")
    
    if start_brace == -1 and start_bracket == -1:
        raise ValueError("JSON не найден в ответе модели")
    
    # Определяем тип JSON по первому символу
    if start_brace != -1 and (start_bracket == -1 or start_brace < start_bracket):
        start_idx = start_brace
        end_char = "}"
    else:
        start_idx = start_bracket
        end_char = "]"
    
    # Находим последнюю закрывающую скобку
    end_idx = text.rfind(end_char)
    if end_idx == -1 or end_idx <= start_idx:
        raise ValueError("Некорректная структура JSON: не найдена закрывающая скобка")
    
    json_str = text[start_idx:end_idx + 1]
    
    # Чиним trailing commas перед } и ]
    json_str = re.sub(r",(\s*[}\]])", r"\1", json_str)
    
    try:
        return json.loads(json_str)
    except json.JSONDecodeError as e:
        raise ValueError(f"Ошибка парсинга JSON: {e}") from e
