"""Task 07: Validator Agent — ревью оценок, выявление critical issues"""
from dataclasses import dataclass


@dataclass
class ValidationResult:
    """Результат валидации оценок."""
    status: str  # "approved" | "needs_revision"
    issues: list[dict]
    overall_assessment: str


class ValidatorAgent:
    """Агент для ревью и валидации оценок."""

    def run(
        self,
        estimates: list,
        rates: dict,
        project_brief: str,
        client
    ) -> ValidationResult:
        """Валидация оценок на предмет адекватности.
        
        Args:
            estimates: Список оценок для валидации.
            rates: Словарь со ставками ролей.
            project_brief: Краткое описание проекта.
            client: OllamaClient для вызова модели.
            
        Returns:
            Результат валидации.
            
        Raises:
            NotImplementedError: Метод будет реализован в Task 07.
        """
        raise NotImplementedError("Task 07")
