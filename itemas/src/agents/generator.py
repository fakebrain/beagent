"""Task 08: Generator Agent — формирование структуры КП в JSON"""


class GeneratorAgent:
    """Агент для формирования структуры коммерческого предложения."""

    def run(
        self,
        estimates: list,
        project_brief: str,
        team_size: int,
        client
    ) -> dict:
        """Генерация структуры КП в формате JSON.
        
        Args:
            estimates: Список валидированных оценок.
            project_brief: Краткое описание проекта.
            team_size: Размер команды по умолчанию.
            client: OllamaClient для вызова модели.
            
        Returns:
            Словарь со структурой КП для рендеринга.
            
        Raises:
            NotImplementedError: Метод будет реализован в Task 08.
        """
        raise NotImplementedError("Task 08")
