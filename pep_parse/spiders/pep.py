"""Паук для сбора информации о документах PEP."""

from collections.abc import Iterator

import scrapy
from scrapy.http import Request, Response

from pep_parse.items import PepParseItem

PEP_DOMAIN = 'peps.python.org'


class PepSpider(scrapy.Spider):
    """Класс собирает сведения о PEP с официального сайта Python."""

    name = 'pep'
    allowed_domains = [PEP_DOMAIN]
    start_urls = [f'https://{PEP_DOMAIN}/']

    def parse(self, response: Response) -> Iterator[Request]:
        """Собирает ссылки на PEP и отправляет запросы на их страницы."""
        pep_links = response.css(
            'section#index-by-category a.pep::attr(href)'
        ).getall()

        for pep_link in pep_links:
            yield response.follow(
                pep_link,
                callback=self.parse_pep,
            )

    def parse_pep(self, response: Response) -> Iterator[PepParseItem]:
        """Извлекает номер, название и статус PEP со страницы документа."""
        title = response.css('h1.page-title').xpath('string(.)').get().strip()
        number = int(title.split()[1])
        name = title.split(' – ', 1)[-1]

        status = (
            response.xpath(
                '//dt[normalize-space(.)="Status:"]/following-sibling::dd[1]'
            )
            .xpath('string(.)')
            .get(default='')
            .strip()
        )

        yield PepParseItem(number=number, name=name, status=status)
