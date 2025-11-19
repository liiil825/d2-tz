from dataclasses import dataclass
from typing import Optional

@dataclass
class CrawlResult:
    """爬取结果数据类"""
    current_tz: Optional[str]
    next_tz: Optional[str]
    next_refresh: Optional[str]
    crawl_time: str
    elapsed_time: float
    screenshot_count: int
    current_url: str
    current_time: Optional[str] = None
    next_time: Optional[str] = None