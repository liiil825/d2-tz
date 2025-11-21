import asyncio
import time
import logging
import platform

from config.logging_config import setup_logging
from config.settings import CrawlerSettings
from crawler.tz_crawler import TZCrawler
from utils.error_handler import ErrorHandler
from utils.screenshot_utils import ScreenshotUtils
from utils.file_manager import FileManager
from utils.notification_utils import NotificationUtils

async def main():
    """主函数"""
    logging.info("========================================")
    logging.info("启动Playwright恐怖地带爬虫...")
    logging.info("========================================")
    
    # 记录启动时的系统信息
    logging.info(f"运行平台: {platform.system()} {platform.release()}")
    logging.info(f"Python版本: {platform.python_version()}")
    
    # 初始化配置和组件
    error_logger = setup_logging()
    settings = CrawlerSettings()
    error_handler = ErrorHandler(error_logger)
    screenshot_utils = ScreenshotUtils(settings)
    file_manager = FileManager(settings)
    notification_utils = NotificationUtils()  # 初始化通知工具
    
    # 创建爬虫实例
    crawler = TZCrawler(settings, error_handler, screenshot_utils)
    
    try:
        start_time = time.time()
        results = await crawler.run()
        total_time = time.time() - start_time
        
        logging.info(f"\n========================================")
        logging.info(f"爬虫运行完成，总耗时: {total_time:.2f}秒")
        logging.info(f"========================================")
        
        if results:
            logging.info(f"\n===== 爬取结果 =====")
            logging.info(f"爬取时间: {results.get('crawl_time', 'N/A')}")
            logging.info(f"当前恐怖地带: {results.get('current_tz', '无法获取')}")
            logging.info(f"下一个恐怖地带: {results.get('next_tz', '无法获取')}")
            logging.info(f"下次刷新: {results.get('next_refresh', '无法获取')}")
            logging.info(f"耗时: {results.get('elapsed_time', 'N/A')}秒")
            logging.info(f"当前URL: {results.get('current_url', 'N/A')}")
            logging.info(f"截图数量: {results.get('screenshot_count', 0)}")
            
            # 保存结果 - 使用固定文件名
            saved_file = file_manager.save_results(results)
            if saved_file:
                logging.info(f"最新结果已保存到: {saved_file}")
            
            # 可选：同时保存带时间戳的历史记录
            history_file = file_manager.save_results_with_timestamp(results)
            if history_file:
                logging.info(f"历史记录已保存到: {history_file}")
            
            # 检查并通知优质恐怖地带（如果通知功能已启用）
            current_tz = results.get('current_tz')
            next_tz = results.get('next_tz')
            logging.info("检查优质恐怖地带...")
            
            # 根据配置决定是否发送通知
            if settings.is_notification_enabled():
                notification_status = notification_utils.check_and_notify_high_quality_tz(current_tz, next_tz)
                if notification_status['current_tz_notified'] or notification_status['next_tz_notified']:
                    logging.info("优质恐怖地带通知已发送")
            else:
                logging.info("通知功能已禁用，跳过通知发送")
        else:
            logging.error("爬取失败，未获取到任何结果")
            logging.warning("请查看 playwright_crawler.log 和 error_logs/ 目录获取详细信息")
    
    except KeyboardInterrupt:
        logging.info("用户中断程序")
    except Exception as e:
        error_type = type(e).__name__
        logging.critical(f"程序崩溃 (类型: {error_type}): {str(e)}")
        error_logger.error(f"程序崩溃: {str(e)}", exc_info=True)
    finally:
        logging.info("程序结束")
        logging.info("========================================")

if __name__ == "__main__":
    try:
        # 运行异步主函数
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("用户中断程序")
    except Exception as e:
        logging.critical(f"程序崩溃: {str(e)}")