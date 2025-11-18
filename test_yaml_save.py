import asyncio
import logging
from utils.file_manager import FileManager
from config.logging_config import setup_logging

# 设置日志
setup_logging()

async def test_yaml_save():
    # 创建测试数据
    test_results = {
        'crawl_time': '2025-11-18 15:00:00',
        'current_tz': '混沌避难所',
        'next_tz': '督瑞尔的房间',
        'next_refresh': '2025-11-18 16:00:00',
        'elapsed_time': 2.5,
        'current_url': 'https://example.com/d2-tz',
        'screenshot_count': 2
    }
    
    # 测试YAML保存功能
    filename = FileManager.save_results_with_timestamp(test_results)
    if filename:
        print(f"测试成功！YAML文件已保存到: {filename}")
    else:
        print("测试失败！无法保存YAML文件")

if __name__ == "__main__":
    asyncio.run(test_yaml_save())