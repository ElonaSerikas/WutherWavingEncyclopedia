# baike_crawler_app/baike_crawler_app/pipelines.py

import nltk
# 注意：首次使用 nltk 需在 Python 解释器中运行：import nltk; nltk.download('punkt')
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from math import log

# --- 简单相关性算法（基于关键词出现次数） ---

class RelevancePipeline:
    
    def __init__(self):
        # 初始化，用于存储所有搜索词，以便在 process_item 中访问
        self.search_term = None
        # 定义一个最低相关性分数（可调整，例如 0.05 或 0.1）
        self.MIN_RELEVANCE_SCORE = 0.05 
        
    def open_spider(self, spider):
        # 在爬虫开始时，从 spider 实例中获取用户输入的搜索词
        # 假设所有 spider 都有 self.search_term 属性
        try:
            self.search_term = spider.search_term
        except AttributeError:
            self.search_term = None
            spider.logger.warning("RelevancePipeline 未能获取到搜索词。跳过相关性检查。")
            
    def calculate_relevance(self, content, search_term):
        """
        简单的相关性计算：计算搜索词中的关键词在内容中的出现频率。
        
        Args:
            content (str): 爬取到的文本内容。
            search_term (str): 用户输入的原始搜索词。
            
        Returns:
            float: 内容的相关性分数 (0.0 到 1.0)。
        """
        if not search_term:
            return 1.0  # 如果没有搜索词，则认为相关
        
        # 将搜索词拆分为关键词 (这里我们只用空格拆分)
        keywords = search_term.lower().split()
        
        # 将内容转为小写并分词 (使用简单的空格分词)
        content_words = content.lower().split()
        total_words = len(content_words)
        
        if total_words == 0:
            return 0.0
            
        score = 0
        for keyword in keywords:
            # 统计关键词在内容中出现的次数
            count = content_words.count(keyword)
            # 权重基于频率
            score += count / total_words
            
        # 返回平均相关性得分（除以关键词数量，避免多关键词带来的高估）
        return score / len(keywords) if keywords else 0.0


    def process_item(self, item, spider):
        """
        处理每个 Item，计算其相关性。
        """
        if self.search_term:
            content = item.get('content', '')
            
            # 计算相关性得分
            relevance_score = self.calculate_relevance(content, self.search_term)
            
            # 只有相关性得分高于阈值的 Item 才会被保留
            if relevance_score >= self.MIN_RELEVANCE_SCORE:
                item['relevance_score'] = round(relevance_score, 4)
                return item
            else:
                # 丢弃不相关的 Item
                spider.logger.info(
                    f"丢弃不相关内容：[{item.get('source')}] - 标题:'{item.get('title')}' (得分: {relevance_score:.4f})"
                )
                raise scrapy.exceptions.DropItem("内容相关性不足")
        
        # 如果没有搜索词，直接保留
        return item