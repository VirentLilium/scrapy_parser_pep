"""Структуры данных для хранения информации о документах PEP."""

import scrapy


class PepParseItem(scrapy.Item):
    """Представляет номер, название и статус документа PEP."""

    number = scrapy.Field()
    name = scrapy.Field()
    status = scrapy.Field()
