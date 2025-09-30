# baike_crawler_app/settings.py

BOT_NAME = 'baike_crawler_app'

SPIDER_MODULES = ['baike_crawler_app.spiders']
NEWSPIDER_MODULE = 'baike_crawler_app.spiders'

# --- 爬虫身份和频率控制 ---
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
DOWNLOAD_DELAY = 1.5 
ROBOTSTXT_OBEY = False 

# --- Pipeline 设置 (启用内容筛选) ---
ITEM_PIPELINES = {
   'baike_crawler_app.pipelines.RelevancePipeline': 300, 
}

# --- 其他设置 ---
AUTOTHROTTLE_ENABLED = True