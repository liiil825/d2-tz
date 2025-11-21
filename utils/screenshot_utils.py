import logging
import os
from datetime import datetime

class ScreenshotUtils:
    """截图工具类"""
    
    def __init__(self, settings):
        self.screenshot_count = 0
        self.settings = settings
        if self.settings.is_screenshot_enabled():
            os.makedirs('screenshots', exist_ok=True)
    
    async def capture_screenshot(self, page, suffix=""):
        """捕获当前页面的截图用于调试"""
        if not self.settings.is_screenshot_enabled():
            logging.debug("截图功能已禁用")
            return None
            
        if not page:
            logging.warning("无法捕获截图，页面未初始化")
            return None
            
        try:
            self.screenshot_count += 1
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
            filename = f"screenshots/tz_crawler_{timestamp}_{suffix}.png"
            await page.screenshot(path=filename, full_page=True)
            logging.info(f"已保存截图: {filename}")
            return filename
        except Exception as e:
            logging.error(f"截图失败: {str(e)}")
            return None