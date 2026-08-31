"""Task 12: Orchestrator + CLI — сборка пайплайна"""
import argparse


def build_parser() -> argparse.ArgumentParser:
    """Построение CLI-парсера аргументов.
    
    CLI параметры:
        --input: Директория с входными файлами ТЗ.
        --output: Директория для выходных файлов.
        --rates: Путь к файлу со ставками.
        --team-size: Размер команды по умолчанию.
        --no-pdf: Не генерировать PDF.
        --force-xlsx: Всегда генерировать XLSX.
        
    Returns:
        Настроенный ArgumentParser.
        
    Raises:
        NotImplementedError: Функция будет реализована в Task 12.
    """
    raise NotImplementedError("Task 12")


def run_pipeline(args) -> None:
    """Запуск полного пайплайна обработки ТЗ.
    
    Пайплайн:
        1. FileLoader — загрузка документов из input/
        2. Chunker — разбиение на chunk'и
        3. Parser Agent — декомпозиция на work items
        4. Estimator Agent — оценка трудозатрат
        5. Validator Agent — ревью оценок
        6. Generator Agent — формирование структуры КП
        7. Renderers — генерация DOCX, XLSX (опц.), PDF (опц.)
        
    Args:
        args: Аргументы командной строки.
        
    Raises:
        NotImplementedError: Функция будет реализована в Task 12.
    """
    raise NotImplementedError("Task 12")


if __name__ == "__main__":
    parser = build_parser()
    args = parser.parse_args()
    run_pipeline(args)
