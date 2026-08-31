# ITEMAS — Мультиагентная система оценки ИТ-проектов

Система принимает технические задания (ТЗ) в разных форматах, оценивает трудозатраты 
через LLM (Qwen 3.5 9B через Ollama) и генерирует коммерческое предложение (КП).

## Структура проекта

```
itemas/
├── config.yaml           # Конфигурация системы
├── rates.json            # Ставки ролей (руб/ЧД)
├── requirements.txt      # Зависимости Python
├── README.md             # Документация
├── .gitignore
├── input/                # Папка для входных ТЗ (DOCX/XLSX/PDF/TXT)
├── output/               # Папка для результатов (КП)
├── logs/                 # Папка для логов
└── src/
    ├── __init__.py
    ├── config.py         # Загрузка конфигурации
    ├── file_loader.py    # Загрузка файлов (Task 02)
    ├── chunker.py        # Разбиение на chunk'и (Task 03)
    ├── ollama_client.py  # Клиент Ollama API (Task 04)
    ├── json_parser.py    # Парсинг JSON-ответов модели
    ├── agents/
    │   ├── __init__.py
    │   ├── parser.py     # Parser Agent (Task 05)
    │   ├── estimator.py  # Estimator Agent (Task 06)
    │   ├── validator.py  # Validator Agent (Task 07)
    │   └── generator.py  # Generator Agent (Task 08)
    ├── renderers/
    │   ├── __init__.py
    │   ├── docx_renderer.py  # DOCX Renderer (Task 09)
    │   ├── xlsx_renderer.py  # XLSX Renderer (Task 10)
    │   └── pdf_renderer.py   # PDF Renderer (Task 11)
    └── orchestrator.py   # CLI + пайплайн (Task 12)
```

## Установка

```bash
pip install -r requirements.txt
```

## Запуск

```bash
python -m src.orchestrator --input ./input --output ./output
```

### CLI параметры

| Параметр | Описание |
|----------|----------|
| `--input` | Директория с входными файлами ТЗ (по умолчанию: `./input`) |
| `--output` | Директория для выходных файлов (по умолчанию: `./output`) |
| `--rates` | Путь к файлу со ставками (по умолчанию: `./rates.json`) |
| `--team-size` | Размер команды по умолчанию (по умолчанию: 3) |
| `--no-pdf` | Не генерировать PDF |
| `--force-xlsx` | Всегда генерировать XLSX-приложение |

## Карта задач (12 Tasks)

| Task | Модуль | Описание |
|------|--------|----------|
| **01** | Project Scaffold | Структура проекта + конфигурационные файлы |
| **02** | File Loader | Чтение DOCX/XLSX/PDF/TXT из `input/` |
| **03** | Chunker | Разбиение текста на логические chunk'и |
| **04** | Ollama Client | Stateless single-turn вызовы к Qwen 3.5 9B |
| **05** | Parser Agent | Декомпозиция ТЗ на work items |
| **06** | Estimator Agent | Оценка work item в ЧД и рублях |
| **07** | Validator Agent | Ревью оценок, выявление critical issues |
| **08** | Generator Agent | Формирование структуры КП в JSON |
| **09** | DOCX Renderer | Генерация основного документа КП |
| **10** | XLSX Renderer | Детализация работ как приложение к КП |
| **11** | PDF Renderer | Конвертация DOCX в PDF |
| **12** | Orchestrator + CLI | Сборка пайплайна + интерфейс командной строки |

## Требования к LLM

- **Ollama**: локальный сервер на `http://localhost:11434`
- **Модель**: `qwen3.5:9b`

Перед запуском убедитесь, что Ollama запущен и модель загружена:

```bash
ollama serve
ollama pull qwen3.5:9b
```

## Архитектурные ограничения

- Каждый вызов модели — единственный `system` + единственный `user` prompt
- История сообщений НЕ передаётся между вызовами
- Входное ТЗ разбивается на chunk'и до подачи в модель
- Промежуточные результаты хранятся во внешней памяти (файлы / RAM оркестратора)
