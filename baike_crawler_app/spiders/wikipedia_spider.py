# baike_crawler_app/spiders/wikipedia_spider.py
import scrapy
from baike_crawler_app.items import BaikeItem
from urllib.parse import quote

class WikipediaSpider(scrapy.Spider):
    name = 'wikipedia'
    allowed_domains = ['zh.wikipedia.org']

    def __init__(self, search_term='Python', *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.search_term = search_term
        
    def start_requests(self):
        encoded_term = quote(self.search_term, safe='')
        start_url = f'https://zh.wikipedia.org/wiki/{encoded_term}'
        
        self.logger.info(f"Wikipedia 正在搜索: {self.search_term}")
        yield scrapy.Request(url=start_url, callback=self.parse)

    def parse(self, response):
        item = BaikeItem()
        item['source'] = self.name
        item['url'] = response.url
        item['title'] = response.xpath('//h1[@id="firstHeading"]/span/text()').get()
        
        paragraphs = response.xpath('//div[@class="mw-parser-output"]/p[not(@class) and normalize-space(.)]').getall()
        content_list = []
        for p_html in paragraphs[:5]:
            p_text = scrapy.Selector(text=p_html).xpath('string(.)').get().strip()
            if p_text:
                content_list.append(p_text)
                
        item['content'] = '\n'.join(content_list)
        yield item