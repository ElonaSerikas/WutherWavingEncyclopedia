# baike_crawler_app/pipelines.py
import scrapy

class RelevancePipeline:
    
    def __init__(self):
        self.search_term = ""
        self.MIN_RELEVANCE_SCORE = 0.05 
        
    def open_spider(self, spider):
        self.search_term = getattr(spider, 'search_term', '').lower()
        if not self.search_term:
            spider.logger.warning("RelevancePipeline 未能获取到搜索词。跳过相关性检查。")
            
    def calculate_relevance(self, content, search_term):
        if not search_term:
            return 1.0  
        
        content_lower = content.lower()
        keywords = search_term.split()
        total_score = 0
        
        for keyword in keywords:
            if keyword in content_lower:
                total_score += content_lower.count(keyword)
        
        total_words = len(content_lower)
        if total_words > 50: 
            return (total_score / total_words) * 100 
        return 0.0 

    def process_item(self, item, spider):
        # 修复：确保 item 是一个 dict 或 Item 实例
        if not isinstance(item, (dict, scrapy.item.Item)):
            spider.logger.error(f"Pipeline 接收到无效的 Item 类型: {type(item)}")
            raise scrapy.exceptions.DropItem("Item 类型错误")
            
        if self.search_term:
            content = item.get('content', '')
            
            relevance_score = self.calculate_relevance(content, self.search_term)
            
            if relevance_score >= self.MIN_RELEVANCE_SCORE:
                item['relevance_score'] = round(relevance_score, 4)
                return item
            else:
                spider.logger.info(
                    f"丢弃不相关内容：[{item.get('source')}] - 标题:'{item.get('title')}' (得分: {relevance_score:.4f})"
                )
                raise scrapy.exceptions.DropItem("内容相关性不足")
        
        return item