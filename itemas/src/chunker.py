"""Task 03: Chunker — разбиение текста на логические chunk'и"""
from dataclasses import dataclass, field


@dataclass
class Chunk:
    """Представление текстового chunk'а."""
    chunk_id: int
    source_file: str
    parent_section: str
    position: int
    total: int
    text: str
    brief_summary: str = ""


class Chunker:
    """Разбиение документов на логические части для обработки моделью."""

    def split(self, documents: list, config: dict) -> list[Chunk]:
        """Разбиение документов на chunk'и.
        
        Args:
            documents: Список документов для разбиения.
            config: Конфигурация чанкинга (min_chars, max_chars, target_chars).
            
        Returns:
            Список chunk'ов.
            
        Raises:
            NotImplementedError: Метод будет реализован в Task 03.
        """
        raise NotImplementedError("Task 03")
