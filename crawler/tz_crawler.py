import asyncio
import time
import random
import logging
from datetime import datetime
from playwright.async_api import TimeoutError as PlaywrightTimeoutError, Error as PlaywrightError

from browser.browser_manager import BrowserManager
from browser.human_behavior import HumanBehaviorSimulator
from utils.error_handler import ErrorHandler
from utils.screenshot_utils import ScreenshotUtils
from utils.file_manager import FileManager
from crawler.element_selectors import CURRENT_TZ_SELECTORS, NEXT_TZ_SELECTORS, REFRESH_SELECTORS, CURRENT_TIME_SELECTORS, NEXT_TIME_SELECTORS

class TZCrawler:
    """恐怖地带爬虫核心类"""
    
    def __init__(self, settings, error_handler, screenshot_utils):
        self.settings = settings
        self.error_handler = error_handler
        self.screenshot_utils = screenshot_utils
        self.browser_manager = BrowserManager(settings)
        self.human_behavior = None
    
    async def run(self):
        """运行爬虫主程序"""
        logging.info(f"开始爬虫运行，最大重试次数: {self.settings.max_retries}")
        
        for retry in range(self.settings.max_retries):
            attempt_info = f"第{retry+1}/{self.settings.max_retries}次尝试"
            logging.info(f"===== {attempt_info} =====")
            
            try:
                # 重置资源状态
                await self.browser_manager.cleanup_resources()
                
                # 初始化浏览器
                logging.info("正在初始化浏览器环境...")
                if not await self.browser_manager.setup_browser():
                    if retry < self.settings.max_retries - 1:
                        delay = self.settings.retry_delay * (2 ** retry) + random.uniform(0, 2)
                        logging.warning(f"浏览器初始化失败，{delay:.2f}秒后进行第{retry+2}次重试...")
                        await asyncio.sleep(delay)
                        continue
                    else:
                        logging.error("所有浏览器初始化重试均失败")
                        return None
                
                # 爬取数据
                logging.info("开始爬取恐怖地带信息...")
                result = await self.crawl_terror_zone()
                
                # 验证结果
                if result:
                    logging.info(f"{attempt_info}完成，返回结果")
                    
                    # 详细记录爬取结果
                    if result.get('current_tz'):
                        logging.info(f"成功获取当前恐怖地带: {result.get('current_tz')}")
                    else:
                        logging.warning("未获取到当前恐怖地带信息")
                        
                    if result.get('next_tz'):
                        logging.info(f"成功获取下一个恐怖地带: {result.get('next_tz')}")
                    else:
                        logging.warning("未获取到下一个恐怖地带信息")
                        
                    if result.get('next_refresh'):
                        logging.info(f"获取到下次刷新时间: {result.get('next_refresh')}")
                    
                    logging.info(f"爬取耗时: {result.get('elapsed_time', 'N/A')}秒")
                    logging.info(f"当前URL: {result.get('current_url', 'N/A')}")
                    logging.info(f"截图数量: {result.get('screenshot_count', 0)}")
                    
                    return result
                
                # 如果爬取失败但还有重试次数，等待后重试
                if retry < self.settings.max_retries - 1:
                    delay = self.settings.retry_delay * (2 ** retry) + random.uniform(0, 2)
                    logging.warning(f"{attempt_info}爬取失败，{delay:.2f}秒后进行第{retry+2}次重试...")
                    await asyncio.sleep(delay)
                
            except KeyboardInterrupt:
                logging.info("用户中断程序")
                await self.browser_manager.cleanup_resources()
                return None
            except Exception as e:
                error_id = await self.error_handler.log_error_with_details(
                    str(e), 
                    "run_error", 
                    f"运行过程（{attempt_info}）",
                    self.browser_manager.page
                )
                error_type = type(e).__name__
                logging.error(f"[{error_id}] {attempt_info}运行过程中出现未预期的错误 ({error_type})")
                
                if retry < self.settings.max_retries - 1:
                    delay = self.settings.retry_delay * (2 ** retry) + random.uniform(0, 2)
                    logging.warning(f"发生错误，{delay:.2f}秒后进行第{retry+2}次重试...")
                    await asyncio.sleep(delay)
            finally:
                # 关闭资源
                await self.browser_manager.cleanup_resources()
        
        logging.error(f"达到最大重试次数 ({self.settings.max_retries})，爬取失败")
        return None

    # 其他方法保持不变...
    async def navigate_to_page(self):
        """导航到目标页面 - 简化版"""
        logging.info(f"开始访问目标网站: {self.settings.url}")
        
        try:
            # 使用更宽松的等待条件，减少超时时间
            await self.browser_manager.page.goto(
                self.settings.url, 
                wait_until='domcontentloaded',  # 只等待DOM加载完成
                timeout=30000  # 30秒超时
            )
            logging.info("页面导航成功")
            return True
            
        except PlaywrightTimeoutError as e:
            logging.warning(f"导航超时: {str(e)}")
            # 即使超时也继续执行，页面可能已经加载了关键内容
            return True
        except Exception as e:
            logging.error(f"导航出错: {str(e)}")
            return False

    async def wait_for_page_load(self):
        """等待页面加载完成 - 简化版"""
        logging.info("开始等待页面加载完成...")
        
        try:
            # 只等待关键元素出现，不等待整个页面完全加载
            await self.browser_manager.page.wait_for_selector('#a2x', timeout=15000)
            logging.info("关键元素#a2x已出现")
        except PlaywrightTimeoutError:
            logging.warning("等待关键元素#a2x超时，继续执行")
        
        try:
            await self.browser_manager.page.wait_for_selector('#x2a', timeout=15000)
            logging.info("关键元素#x2a已出现")
        except PlaywrightTimeoutError:
            logging.warning("等待关键元素#x2a超时，继续执行")
            
    async def check_page_status(self):
        """检查页面状态"""
        current_url = self.browser_manager.page.url
        page_title = await self.browser_manager.page.title()
        logging.info(f"当前页面URL: {current_url}")
        logging.info(f"页面标题: {page_title}")
        
        # 检查是否被重定向或遇到验证码
        if "captcha" in current_url.lower() or "verify" in current_url.lower():
            logging.error("检测到可能的验证码页面")
            await self.screenshot_utils.capture_screenshot(self.browser_manager.page, "captcha_detected")
        
        return current_url, page_title
    
    async def get_element_content(self, element_id, element_name):
        """获取指定元素的内容"""
        logging.info(f"使用JavaScript直接获取#{element_id}元素内容...")
        try:
            content = await self.browser_manager.page.evaluate(f'''
                () => {{
                    const element = document.getElementById("{element_id}");
                    if (!element) return null;
                    
                    // 首先尝试innerHTML
                    let content = element.innerHTML;
                    if (content) {{
                        // 处理可能的<br>标签和其他HTML元素
                        content = content.replace(/<br\\s*\\/?>/gi, ' / ');
                        // 移除其他HTML标签
                        content = content.replace(/<[^>]*>/g, '');
                        // 清理空白字符
                        content = content.trim();
                        return content;
                    }}
                    
                    // 如果innerHTML为空，尝试textContent
                    content = element.textContent;
                    return content ? content.trim() : null;
                }}
            ''')
            
            if content:
                logging.info(f"成功获取{element_name}: {content}")
                # 高亮显示元素
                await self.browser_manager.page.evaluate(f'''
                    () => {{
                        const element = document.getElementById("{element_id}");
                        if (element) {{
                            element.style.border = '2px solid green';
                            element.style.backgroundColor = 'rgba(0, 255, 0, 0.2)';
                        }}
                    }}
                ''')
                await self.screenshot_utils.capture_screenshot(
                    self.browser_manager.page, 
                    f"{element_name}_found"
                )
            else:
                logging.warning(f"未能获取#{element_id}元素内容")
                
            return content
        except Exception as e:
            logging.error(f"获取#{element_id}元素内容时出错: {str(e)}")
            return None
    
    async def crawl_terror_zone(self):
        """爬取恐怖地带信息"""
        crawl_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        start_time = time.time()
        
        try:
            if not self.browser_manager.page:
                logging.error("页面未初始化")
                return None
            
            # 导航到页面
            await self.navigate_to_page()
            
            # 等待页面加载
            await self.wait_for_page_load()
            
            # 随机等待
            wait_time = random.uniform(*self.settings.wait_time_range)
            logging.info(f"随机等待 {wait_time:.2f} 秒")
            await asyncio.sleep(wait_time)
            
            # 检查页面状态
            current_url, page_title = await self.check_page_status()
            
            # 初始化人类行为模拟器
            self.human_behavior = HumanBehaviorSimulator(self.browser_manager.page)
            
            # 捕获初始页面状态
            await self.screenshot_utils.capture_screenshot(self.browser_manager.page, "initial_state")
            
            # 模拟人类行为
            await self.human_behavior.simulate_enhanced_behavior()
            
            # 获取当前恐怖地带信息
            current_tz = await self.get_element_content("a2x", "当前恐怖地带")
            
            # 获取下一个恐怖地带信息
            next_tz = await self.get_element_content("x2a", "下一个恐怖地带")
            
            # 获取当前时间信息
            current_time = await self.get_element_content("current-time", "当前时间")
            
            # 获取下一时间信息
            next_time = await self.get_element_content("next-time", "下一时间")
            
            # 如果找不到信息，尝试备选方法
            if not current_tz or not next_tz:
                current_tz, next_tz = await self._try_alternative_methods(current_tz, next_tz)
            
            # 计算爬取耗时
            elapsed_time = time.time() - start_time
            
            result = {
                'current_tz': current_tz,
                'next_tz': next_tz,
                'current_time': current_time,
                'next_time': next_time,
                'crawl_time': crawl_time,
                'elapsed_time': round(elapsed_time, 2),
                'screenshot_count': self.screenshot_utils.screenshot_count,
                'current_url': current_url
            }
            
            logging.info(f"爬取完成，耗时: {elapsed_time:.2f}秒")
            self._log_crawl_result(result)
            
            return result
        
        except PlaywrightTimeoutError:
            error_id = await self.error_handler.log_error_with_details(
                "爬取操作超时", 
                "crawl_timeout", 
                "整体爬取过程",
                self.browser_manager.page
            )
            logging.error(f"[{error_id}] 爬取超时，页面加载或元素定位失败")
            return None
        except PlaywrightError as e:
            error_id = await self.error_handler.log_error_with_details(
                str(e), 
                "playwright_error", 
                "爬取过程",
                self.browser_manager.page
            )
            error_type = type(e).__name__
            logging.error(f"[{error_id}] Playwright错误 (类型: {error_type})")
            return None
        except Exception as e:
            error_id = await self.error_handler.log_error_with_details(
                str(e), 
                "unknown_error", 
                "爬取过程",
                self.browser_manager.page
            )
            error_type = type(e).__name__
            logging.error(f"[{error_id}] 未知错误 (类型: {error_type})")
            return None
        
    async def _try_alternative_methods(self, current_tz, next_tz):
        """尝试备选方法获取恐怖地带信息"""
        logging.warning("无法直接获取完整的恐怖地带信息，尝试解析页面")
        
        # 这里简化实现，你可以根据需要添加更复杂的备选逻辑
        if not current_tz:
            try:
                # 尝试其他选择器
                for selector_info in CURRENT_TZ_SELECTORS[1:]:
                    try:
                        element = await self.browser_manager.page.query_selector(selector_info["selector"])
                        if element:
                            current_tz = await element.text_content()
                            current_tz = current_tz.strip() if current_tz else None
                            if current_tz:
                                logging.info(f"通过备选选择器获取当前恐怖地带: {current_tz}")
                                break
                    except Exception:
                        continue
            except Exception as e:
                logging.warning(f"备选方法获取当前恐怖地带失败: {str(e)}")
        
        if not next_tz:
            try:
                # 尝试其他选择器
                for selector_info in NEXT_TZ_SELECTORS[1:]:
                    try:
                        element = await self.browser_manager.page.query_selector(selector_info["selector"])
                        if element:
                            next_tz = await element.text_content()
                            next_tz = next_tz.strip() if next_tz else None
                            if next_tz:
                                logging.info(f"通过备选选择器获取下一个恐怖地带: {next_tz}")
                                break
                    except Exception:
                        continue
            except Exception as e:
                logging.warning(f"备选方法获取下一个恐怖地带失败: {str(e)}")
        
        return current_tz, next_tz
    
    async def _get_refresh_time(self):
        """获取刷新时间"""
        next_refresh = None
        try:
            for selector_info in REFRESH_SELECTORS:
                try:
                    element = await self.browser_manager.page.query_selector(selector_info["selector"])
                    if element:
                        next_refresh = await element.text_content()
                        next_refresh = next_refresh.strip() if next_refresh else None
                        if next_refresh:
                            logging.info(f"获取到下次刷新时间: {next_refresh}")
                            break
                except Exception:
                    continue
        except Exception as e:
            logging.warning(f"获取刷新时间时出错: {str(e)}")
        
        return next_refresh
    
    def _log_crawl_result(self, result):
        """记录爬取结果"""
        if result.get('current_tz') and result.get('next_tz'):
            logging.info(f"爬取成功: 当前恐怖地带={result.get('current_tz')}, 下一个={result.get('next_tz')}")
        else:
            if result.get('current_tz'):
                logging.warning(f"只获取到当前恐怖地带: {result.get('current_tz')}，未获取到下一个恐怖地带")
            elif result.get('next_tz'):
                logging.warning(f"只获取到下一个恐怖地带: {result.get('next_tz')}，未获取到当前恐怖地带")
            else:
                logging.warning("未能爬取到恐怖地带信息")