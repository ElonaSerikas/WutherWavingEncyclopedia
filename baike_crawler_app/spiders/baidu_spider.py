# baike_crawler_app/spiders/baidu_spider.py
import scrapy
from baike_crawler_app.items import BaikeItem
from urllib.parse import quote

class BaiduSpider(scrapy.Spider):
    name = 'baidu'
    allowed_domains = ['baike.baidu.com']

    custom_settings = {
        'DOWNLOAD_DELAY': 2,
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    def __init__(self, search_term='Python', *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.search_term = search_term

    def start_requests(self):
        encoded_term = quote(self.search_term, safe='')
        start_url = f'https://baike.baidu.com/item/{encoded_term}' 
        
        self.logger.info(f"Baidu 正在搜索: {self.search_term}")
        yield scrapy.Request(url=start_url, callback=self.parse)
        
    def parse(self, response):
        item = BaikeItem()
        item['source'] = self.name
        item['url'] = response.url
        item['title'] = response.xpath('//dd[@class="lemmaWgt-lemmaTitle-title"]/h1/text()').get()
        
        summary_div = response.xpath('//div[@class="lemma-summary"]')
        content_text = summary_div.xpath('.//text()').getall()
        
        cleaned_content = [t.strip() for t in content_text if t.strip()]
        item['content'] = '\n'.join(cleaned_content)
        yield item