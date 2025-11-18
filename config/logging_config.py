import logging
import os

def setup_logging():
    """配置日志系统"""
    # 创建错误日志和截图目录
    os.makedirs('error_logs', exist_ok=True)
    os.makedirs('screenshots', exist_ok=True)

    # 配置主日志
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('playwright_crawler.log', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )

    # 创建专门用于错误的logger
    error_logger = logging.getLogger('error_logger')
    error_logger.setLevel(logging.ERROR)
    error_handler = logging.FileHandler('error_logs/crawler_errors.log', encoding='utf-8')
    error_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s\n%(exc_info)s'))
    error_logger.addHandler(error_handler)
    
    return error_logger