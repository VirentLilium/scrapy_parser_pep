"""Подсчёт статистики статусов документов PEP."""

import csv
from collections import defaultdict
from datetime import datetime

from pep_parse.constants import RESULTS_DIR


class PepParsePipeline:
    """Собирает статистику PEP по статусам и сохраняет её в CSV."""

    def __init__(self):
        """Инициализирует директорию для результатов."""
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    def open_spider(self, spider):
        """Инициализирует счётчики статусов."""
        self.status_count = defaultdict(int)

    def process_item(self, item, spider):
        """Учитывает статус очередного PEP."""
        status = item['status']
        self.status_count[status] += 1
        return item

    def close_spider(self, spider):
        """Сохраняет сводку по статусам после завершения парсинга."""
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = RESULTS_DIR / f'status_summary_{timestamp}.csv'
        total = sum(self.status_count.values())

        rows = (
            ('Статус', 'Количество'),
            *self.status_count.items(),
            ('Total', total),
        )

        with open(filename, 'w', encoding='utf-8', newline='') as file:
            writer = csv.writer(file, dialect=csv.excel)
            writer.writerows(rows)
