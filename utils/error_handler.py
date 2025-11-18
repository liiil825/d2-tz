import logging
import traceback
from datetime import datetime

class ErrorHandler:
    """错误处理器"""
    
    def __init__(self, error_logger):
        self.error_logger = error_logger
    
    async def log_error_with_details(self, error, error_type="general", action="", page=None):
        """记录详细的错误信息，包括堆栈跟踪和截图"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        error_id = f"{timestamp}_{error_type}"
        
        # 记录错误日志
        error_message = f"在{action}时发生错误: {str(error)}"
        logging.error(error_message)
        
        # 记录详细的堆栈跟踪到错误日志文件
        self.error_logger.error(f"[{error_id}] {error_message}\n{traceback.format_exc()}")
        
        # 如果提供了页面，尝试捕获截图
        if page:
            try:
                screenshot_count = 0
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
                filename = f"screenshots/tz_crawler_{timestamp}_error_{error_type}.png"
                await page.screenshot(path=filename, full_page=True)
                logging.info(f"错误截图已保存: {filename}")
            except Exception as screenshot_error:
                logging.error(f"截图失败: {str(screenshot_error)}")
        
        return error_id