class CrawlerSettings:
    """爬虫配置类 - 简化版"""
    def __init__(self):
        self.url = "https://d2emu.com/tz-china"
        self.max_retries = 2  # 减少重试次数
        self.retry_delay = 3  # 减少重试延迟
        self.navigation_timeout = 30000  # 30秒超时
        self.wait_time_range = (2, 4)   # 减少等待时间
        
        # 简化浏览器配置
        self.browser_args = [
            '--no-sandbox',
            '--disable-setuid-sandbox',
            '--disable-dev-shm-usage',
            '--disable-gpu',
            '--window-size=1920,1080',
            '--disable-blink-features=AutomationControlled',
        ]
        
        self.context_settings = {
            'user_agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36",
            'viewport': {"width": 1920, "height": 1080},
            'ignore_https_errors': True,
        }