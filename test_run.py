# test_run.py
import asyncio
import logging
from config.logging_config import setup_logging
from config.settings import CrawlerSettings
from crawler.tz_crawler import TZCrawler
from utils.error_handler import ErrorHandler
from utils.screenshot_utils import ScreenshotUtils

async def test_crawler():
    """测试爬虫"""
    print("开始测试爬虫...")
    
    # 设置日志
    error_logger = setup_logging()
    logging.info("日志系统初始化完成")
    
    # 初始化组件
    settings = CrawlerSettings()
    error_handler = ErrorHandler(error_logger)
    screenshot_utils = ScreenshotUtils()
    
    # 创建爬虫实例
    crawler = TZCrawler(settings, error_handler, screenshot_utils)
    
    try:
        print("开始运行爬虫...")
        result = await crawler.run()
        
        if result:
            print(f"爬取成功: {result}")
        else:
            print("爬取失败")
            
    except Exception as e:
        print(f"爬虫运行出错: {e}")
        logging.error(f"爬虫运行出错: {e}")

if __name__ == "__main__":
    asyncio.run(test_crawler())