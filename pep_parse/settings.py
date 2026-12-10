"""Настройки Scrapy-проекта для сбора и экспорта документов PEP."""

BOT_NAME = 'pep_parse'

# Поиск и регистрация пауков.
SPIDER_MODULES = ['pep_parse.spiders']
NEWSPIDER_MODULE = 'pep_parse.spiders'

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
    'results/pep_%(time)s.csv': {
        'format': 'csv',
        'fields': {
            'number': 'Номер',
            'name': 'Название',
            'status': 'Статус',
        },
        'encoding': 'utf-8',
        'mode': 'overwrite',
    },
}
