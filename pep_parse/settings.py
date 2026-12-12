"""Настройки Scrapy-проекта для сбора и экспорта документов PEP."""

from pep_parse.constants import RESULTS_DIR

BOT_NAME = 'pep_parse'

# Поиск и регистрация пауков.
NEWSPIDER_MODULE = f'{BOT_NAME}.spiders'
SPIDER_MODULES = (NEWSPIDER_MODULE,)

# Ограничения запросов к сайту.
ROBOTSTXT_OBEY = True

# Настройки разрешения DNS-имён.
DNS_RESOLVER = 'scrapy.resolver.CachingHostnameResolver'

# Обработка собранных данных.
ITEM_PIPELINES = {
    f'{BOT_NAME}.pipelines.PepParsePipeline': 300,
}

# Настройки экспорта CSV.
FEED_EXPORT_ENCODING = 'utf-8'

FEEDS = {
    f'{RESULTS_DIR.name}/pep_%(time)s.csv': {
        'format': 'csv',
        'fields': ['number', 'name', 'status'],
        'overwrite': True,
    },
}
