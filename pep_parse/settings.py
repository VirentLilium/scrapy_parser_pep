"""Настройки Scrapy-проекта для сбора и экспорта документов PEP."""

from pep_parse.constants import RESULTS_DIR

BOT_NAME = 'pep_parse'

# Поиск и регистрация пауков.
NEWSPIDER_MODULE = 'pep_parse.spiders'
SPIDER_MODULES = [NEWSPIDER_MODULE]

ADDONS = {}

# Ограничения запросов к сайту.
ROBOTSTXT_OBEY = True
CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

# Обработка собранных данных.
ITEM_PIPELINES = {
    'pep_parse.pipelines.PepParsePipeline': 300,
}

DOWNLOADER_MIDDLEWARE_RESPONSE_EXCEPTIONS = True

# Настройки экспорта CSV.
FEED_EXPORT_ENCODING = 'utf-8'
FEED_MODE = 'create'

FEEDS = {
    f'{RESULTS_DIR.name}/pep_%(time)s.csv': {
        'format': 'csv',
        'fields': ['number', 'name', 'status'],
        'encoding': 'utf-8',
        'mode': 'overwrite',
    },
}
