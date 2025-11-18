import logging
import random
from playwright.async_api import async_playwright, Error as PlaywrightError

class BrowserManager:
    """浏览器管理器"""
    
    def __init__(self, settings):
        self.settings = settings
        self.browser = None
        self.page = None
        self.context = None
        self.playwright = None
    
    async def setup_browser(self):
        """配置并启动Playwright浏览器"""
        try:
            logging.info("开始初始化Playwright浏览器...")
            self.playwright = await async_playwright().start()
            logging.info("Playwright实例已启动")
            
            # 创建浏览器实例
            self.browser = await self.playwright.chromium.launch(
                headless=True,
                args=self.settings.browser_args,
                slow_mo=random.uniform(10, 50)
            )
            logging.info("Chromium浏览器已启动，配置了增强的反检测参数")
            
            # 创建新的浏览器上下文
            self.context = await self.browser.new_context(**self.settings.context_settings)
            logging.info("浏览器上下文创建完成，已设置用户代理和浏览器指纹特征")
            
            # 添加防止检测的脚本
            await self._add_anti_detection_scripts()
            
            # 创建新页面
            self.page = await self.context.new_page()
            logging.info("新页面已创建")
            
            # 设置页面超时
            self.page.set_default_timeout(self.settings.navigation_timeout)
            self.page.set_default_navigation_timeout(self.settings.navigation_timeout)
            logging.info("页面配置完成")
            
            logging.info("Playwright浏览器初始化成功")
            return True
            
        except PlaywrightError as e:
            error_type = type(e).__name__
            logging.error(f"Playwright浏览器初始化失败 (类型: {error_type}): {str(e)}")
            return False
        except Exception as e:
            error_type = type(e).__name__
            logging.error(f"浏览器初始化失败 (类型: {error_type}): {str(e)}")
            return False
    
    async def _add_anti_detection_scripts(self):
        """添加防止检测的脚本"""
        await self.context.add_init_script("""
            // 删除可能泄露自动化测试的属性
            delete navigator.__proto__.webdriver;
            delete Object.getPrototypeOf(navigator).webdriver;
            
            // 修改网页可见性API
            Object.defineProperty(document, 'visibilityState', {
                get: () => 'visible'
            });
            
            // 修改一些常见的自动化检测标志
            Object.defineProperty(navigator, 'languages', {
                get: () => ['zh-CN', 'zh', 'en-US', 'en']
            });
            
            // 模拟真实的插件和MIME类型
            Object.defineProperty(navigator, 'plugins', {
                get: () => [1, 2, 3, 4, 5]
            });
            Object.defineProperty(navigator, 'mimeTypes', {
                get: () => [1, 2, 3, 4, 5]
            });
        """)
    
    async def cleanup_resources(self):
        """清理所有资源"""
        try:
            if self.page:
                await self.page.close()
                logging.info("页面已关闭")
            
            if self.context:
                await self.context.close()
                logging.info("浏览器上下文已关闭")
            
            if self.browser:
                await self.browser.close()
                logging.info("浏览器已关闭")
            
            if self.playwright:
                await self.playwright.stop()
                logging.info("Playwright实例已停止")
            
            # 重置所有属性
            self.page = None
            self.context = None
            self.browser = None
            self.playwright = None
            
        except Exception as e:
            logging.error(f"清理资源时出错: {str(e)}")