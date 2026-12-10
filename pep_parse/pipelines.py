"""Подсчёт статистики статусов документов PEP."""

import csv
from datetime import datetime
from pathlib import Path


class PepParsePipeline:
    """Собирает статистику PEP по статусам и сохраняет её в CSV."""

    def open_spider(self, spider):
        """Инициализирует счётчики статусов."""
        feeds = spider.crawler.settings.getdict('FEEDS')
        feed_path = next(iter(feeds))
        self.results_dir = Path(feed_path).parent

        self.results_dir.mkdir(parents=True, exist_ok=True)
        self.statuses = {}

    def process_item(self, item, spider):
        """Учитывает статус очередного PEP."""
        status = item['status']
        self.statuses[status] = self.statuses.get(status, 0) + 1
        return item

    def close_spider(self, spider):
        """Сохраняет сводку по статусам после завершения парсинга."""
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = self.results_dir / f'status_summary_{timestamp}.csv'

        total = sum(self.statuses.values())

        with open(filename, 'w', encoding='utf-8', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Статус', 'Количество'])

            for status, count in self.statuses.items():
                writer.writerow([status, count])

            writer.writerow(['Total', total])
