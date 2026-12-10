# Парсер документов PEP на Scrapy

## Описание проекта

**Scrapy Parser PEP** — парсер документов PEP, разработанный с использованием Scrapy.

Парсер собирает информацию о документах PEP с официального сайта [peps.python.org](https://peps.python.org/), сохраняет список документов в CSV-файл и формирует сводку по их статусам.

### Возможности

- Автоматический сбор ссылок на документы PEP.
- Извлечение номера, названия и текущего статуса каждого документа.
- Использование Scrapy Items для хранения данных.
- Подсчёт количества документов по статусам.
- Экспорт результатов в CSV.

## Технологии

- Python 3
- Scrapy
- CSV
- pytest

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/VirentLilium/scrapy_parser_pep.git
cd scrapy_parser_pep
```

### 2. Создание виртуального окружения

```bash
python -m venv venv
```

Активация виртуального окружения:

**Windows (Git Bash):**

```bash
source venv/Scripts/activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Запуск парсера

Из корневой директории проекта выполните:

```bash
scrapy crawl pep
```

Результаты будут сохранены в директорию `results/`.

## Результаты парсинга

Парсер создаёт два CSV-файла.

### 1. Список документов PEP

**Имя файла:** `pep_ДатаВремя.csv`

Пример содержимого:

| number | name | status |
|---|---|---|
| 8 | Style Guide for Python Code | Active |
| 20 | The Zen of Python | Active |

Файл содержит три столбца:

- `number` — номер документа PEP.
- `name` — название документа.
- `status` — статус документа, полученный с его страницы.

### 2. Сводка по статусам PEP

**Имя файла:** `status_summary_ДатаВремя.csv`

Пример содержимого с условными значениями:

| Статус | Количество |
|---|---:|
| Active | 50 |
| Final | 100 |
| Draft | 30 |
| Total | 180 |

В последней строке `Total` указывается общее количество обработанных документов.

## Структура проекта

```text
scrapy_parser_pep/
├── pep_parse/
│   ├── spiders/
│   │   ├── __init__.py
│   │   └── pep.py
│   ├── __init__.py
│   ├── items.py
│   ├── middlewares.py
│   ├── pipelines.py
│   └── settings.py
├── results/
│   ├── pep_ДатаВремя.csv
│   └── status_summary_ДатаВремя.csv
├── tests/
├── .flake8
├── .gitignore
├── README.md
├── pytest.ini
├── requirements.txt
└── scrapy.cfg
```

## Feeds

Настройки экспорта находятся в `pep_parse/settings.py`. Механизм Feeds сохраняет данные о каждом документе в `pep_ДатаВремя.csv`.

## Тестирование

Для запуска автотестов выполните из корневой директории проекта:

```bash
pytest
```

## Источники

- [Официальный сайт PEP](https://peps.python.org/)
- [Документация Scrapy](https://docs.scrapy.org/en/latest/)
- [Документация Python](https://docs.python.org/3/)