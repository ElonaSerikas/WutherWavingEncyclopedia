# baike_crawler_app/spiders/kuro_spider.py
import scrapy
from baike_crawler_app.items import BaikeItem
from urllib.parse import quote

class KuroSpider(scrapy.Spider):
    name = 'kuro'
    allowed_domains = ['kujibox.com'] 
    # ... (设置不变) ...

    def __init__(self, search_term='Jiyan', *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.search_term = search_term

    def start_requests(self):
        encoded_term = quote(self.search_term, safe='')
        start_url = f'https://www.kujibox.com/wuwawiki/search?q={encoded_term}' 
        
        self.logger.info(f"Kuro百科 正在搜索: {self.search_term}")
        yield scrapy.Request(url=start_url, callback=self.parse_search_result)
        
    def parse_search_result(self, response):
        first_link = response.css('.search-result-list a::attr(href)').get()
        
        if first_link:
            # 找到链接，跟随链接进行解析
            yield response.follow(first_link, callback=self.parse)
        else:
            # 未找到链接，直接解析当前搜索页，如果能找到内容，则返回 Item
            self.logger.warning(f"未在库街区找到搜索结果，尝试直接解析: {response.url}.")
            
            # **核心修复：直接调用 self.parse 并返回 Item 实例**
            # (注意：如果 parse() 返回 Item，这里无需 yield)
            for item in self.parse(response):
                yield item

    def parse(self, response):
        item = BaikeItem()
        item['source'] = self.name
        item['url'] = response.url
        
        # 库街区解析逻辑 (这里需要保证在所有情况下都返回 Item)
        title_text = response.css('.wiki-title-content span::text').get()
        item['title'] = title_text.strip() if title_text else "标题未找到"
        
        content_container = response.css('.wiki-detail-content')
        content_elements = content_container.xpath('.//p[normalize-space(.)]/text()').getall()
        
        cleaned_content = [t.strip() for t in content_elements if t.strip()][:5]
        item['content'] = '\n'.join(cleaned_content)
        
        # 只有在内容不为空时，才 yield Item，否则返回空，避免 Pipeline 错误
        if item['title'] != "标题未找到" and item['content']:
            yield item
        else:
            # 返回一个空的 Item，让 Pipeline 丢弃它，防止日志报错
            yield item # 此时 item['content']可能为空，会被 Pipeline 丢弃。