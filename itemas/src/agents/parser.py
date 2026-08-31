"""Task 05: Parser Agent — декомпозиция ТЗ на work items"""
from dataclasses import dataclass


@dataclass
class WorkItem:
    """Представление элемента работы из ТЗ."""
    title: str
    description: str
    category: str
    complexity: str
    required_roles: list[str]
    dependencies: list[str]


class ParserAgent:
    """Агент для декомпозиции технического задания на work items."""

    def run(self, chunks: list, rates: dict, client) -> tuple[list[WorkItem], list]:
        """Декомпозиция ТЗ на work items.
        
        Args:
            chunks: Список chunk'ов с текстом ТЗ.
            rates: Словарь со ставками ролей.
            client: OllamaClient для вызова модели.
            
        Returns:
            Кортеж (список work items, список ошибок/предупреждений).
            
        Raises:
            NotImplementedError: Метод будет реализован в Task 05.
        """
        raise NotImplementedError("Task 05")
