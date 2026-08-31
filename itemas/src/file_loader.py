"""Task 02: File Loader — чтение DOCX/XLSX/PDF/TXT из input/"""
from dataclasses import dataclass


@dataclass
class Document:
    """Представление загруженного документа."""
    filename: str
    format: str
    text: str
    metadata: dict


class FileLoader:
    """Загрузчик файлов из различных форматов."""

    def load_all(self, input_dir: str) -> list[Document]:
        """Загрузка всех документов из указанной директории.
        
        Args:
            input_dir: Путь к директории с входными файлами.
            
        Returns:
            Список загруженных документов.
            
        Raises:
            NotImplementedError: Метод будет реализован в Task 02.
        """
        raise NotImplementedError("Task 02")
