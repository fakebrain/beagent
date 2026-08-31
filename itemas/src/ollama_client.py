"""Task 04: Ollama Client — stateless single-turn вызовы к Qwen 3.5 9B"""


class OllamaClient:
    """Клиент для взаимодействия с локальным Ollama API."""

    def __init__(self, config: dict) -> None:
        """Инициализация клиента.
        
        Args:
            config: Конфигурация Ollama (url, model, temperature, etc.).
        """
        pass

    def call(self, system_prompt: str, user_prompt: str, agent_name: str = "") -> str:
        """STATELESS вызов модели.
        
        messages содержит РОВНО 2 элемента: system + user.
        История сообщений НЕ передаётся.
        
        Args:
            system_prompt: Системный промпт с ролью и инструкциями.
            user_prompt: Пользовательский промпт с задачей.
            agent_name: Имя агента для логгирования.
            
        Returns:
            Текстовый ответ от модели.
            
        Raises:
            NotImplementedError: Метод будет реализован в Task 04.
        """
        raise NotImplementedError("Task 04")
