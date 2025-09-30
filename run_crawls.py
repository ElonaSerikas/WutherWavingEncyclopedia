# run_crawls.py
# 核心启动器，支持自定义搜索，并支持 GUI 传递输出路径。

from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings
import os
import sys

# 确保 Python 能够找到项目模块 (解决 ModuleNotFoundError)
if os.getcwd() not in sys.path:
    sys.path.append(os.getcwd())

# --- 核心启动函数 ---
def start_crawlers(search_term, output_path, output_filename='results'):
    """
    启动所有百科爬虫，并将结果存入指定的绝对路径。
    
    Args:
        search_term (str): 搜索关键词。
        output_path (str): 结果文件的绝对路径 (包含文件夹和文件名基础)。
        output_filename (str): 仅用于构造最终文件名。
    """
    
    settings = get_project_settings()
    
    # ----------------------------------------------------
    # 路径逻辑：直接使用传入的 output_path 构造最终文件路径
    # ----------------------------------------------------
    
    # 移除文件扩展名，确保 clean
    base_file_name = os.path.splitext(output_filename)[0]
    
    # 构造最终输出文件名 (绝对路径)
    output_file_name = f"{base_file_name}_{search_term}.json"
    
    # 使用 os.path.join 确保路径兼容 Windows
    output_file_path = os.path.join(output_path, output_file_name)
    
    # 配置统一输出文件路径和格式
    settings.set('FEEDS', {
        output_file_path: { 
            'format': 'json', 
            'encoding': 'utf8',
            'overwrite': True,
        }
    }, priority='cmdline')

    settings.set('LOG_LEVEL', 'INFO', priority='cmdline')
    
    process = CrawlerProcess(settings)
    
    spider_names = ['wikipedia', 'baidu', 'moegirl', 'kuro']
    
    print(f"\n--- 🚀 启动爬取任务：搜索 '{search_term}' ---\n")
    
    for name in spider_names:
        process.crawl(name, search_term=search_term)
        print(f"   [INFO] 已调度爬虫: {name}")

    process.start() 
    
    print(f"\n--- ✅ 爬取完成！结果已保存到 {output_file_path} ---\n")


if __name__ == '__main__':
    # CMD 模式下的硬编码路径，用于测试
    search = input("请输入您想搜索的条目（例如：忌炎）：")
    if search.strip():
        # 默认输出到根目录的 crawled_data 文件夹
        default_output_dir = os.path.join(os.getcwd(), "crawled_data")
        if not os.path.exists(default_output_dir):
            os.makedirs(default_output_dir)
            
        start_crawlers(search_term=search.strip(), output_path=default_output_dir)
    else:
        print("搜索词不能为空。")