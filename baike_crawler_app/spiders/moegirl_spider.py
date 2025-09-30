# baike_crawler_app/spiders/moegirl_spider.py
import scrapy
from baike_crawler_app.items import BaikeItem
from urllib.parse import quote

class MoegirlSpider(scrapy.Spider):
    name = 'moegirl'
    allowed_domains = ['zh.moegirl.org.cn']

    custom_settings = {
        'DOWNLOAD_DELAY': 1.5,
    }

    def __init__(self, search_term='Python', *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.search_term = search_term

    def start_requests(self):
        encoded_term = quote(self.search_term, safe='')
        start_url = f'https://zh.moegirl.org.cn/{encoded_term}'
        
        self.logger.info(f"Moegirl 正在搜索: {self.search_term}")
        yield scrapy.Request(url=start_url, callback=self.parse)
        
    def parse(self, response):
        item = BaikeItem()
        item['source'] = self.name
        item['url'] = response.url
        item['title'] = response.xpath('//h1[@id="firstHeading"]/text()').get()
        
        paragraphs = response.xpath('//div[@class="mw-parser-output"]/p[not(@class) and normalize-space(.)]').getall()
        content_list = []
        for p_html in paragraphs[:5]:
            p_text = scrapy.Selector(text=p_html).xpath('string(.)').get().strip()
            if p_text:
                content_list.append(p_text)
                
        item['content'] = '\n'.join(content_list)
        yield item