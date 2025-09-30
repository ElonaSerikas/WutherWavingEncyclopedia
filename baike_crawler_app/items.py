# baike_crawler_app/items.py
import scrapy

class BaikeItem(scrapy.Item):
    source = scrapy.Field()
    title = scrapy.Field()
    content = scrapy.Field()
    url = scrapy.Field()
    relevance_score = scrapy.Field() # 新增相关性得分