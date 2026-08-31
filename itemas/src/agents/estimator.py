"""Task 06: Estimator Agent — оценка work item в ЧД и рублях"""
from dataclasses import dataclass


@dataclass
class Estimate:
    """Представление оценки work item."""
    work_item_title: str
    estimates: list[dict]  # [{role, days, rate_rub, cost_rub, justification}]
    total_days: float
    total_cost_rub: int
    risks: list[str]
    assumptions: list[str]


class EstimatorAgent:
    """Агент для оценки трудозатрат work items."""

    def run(
        self,
        work_items: list,
        rates: dict,
        project_brief: str,
        client
    ) -> list[Estimate]:
        """Оценка work items в человеко-днях и рублях.
        
        Args:
            work_items: Список work items для оценки.
            rates: Словарь со ставками ролей.
            project_brief: Краткое описание проекта.
            client: OllamaClient для вызова модели.
            
        Returns:
            Список оценок для каждого work item.
            
        Raises:
            NotImplementedError: Метод будет реализован в Task 06.
        """
        raise NotImplementedError("Task 06")
