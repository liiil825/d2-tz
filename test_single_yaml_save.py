#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试脚本：验证修改后的save_results_with_timestamp方法
确保所有记录都保存到单一YAML文件，且使用英文key，不包含下次刷新字段
"""

import sys
import os
from datetime import datetime

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.file_manager import FileManager

def test_single_yaml_save():
    """测试单一YAML文件保存功能"""
    print("开始测试单一YAML文件保存功能...")
    
    # 测试数据1
    test_data1 = {
        'crawl_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'current_tz': '混沌避难所',
        'next_tz': '古代通道',
        'next_refresh': '2025-11-18 16:00:00',  # 这个字段应该被忽略
        'elapsed_time': 1.5,
        'current_url': 'https://example.com/tz',
        'screenshot_count': 2
    }
    
    # 测试数据2（用于验证累积保存）
    test_data2 = {
        'crawl_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'current_tz': '古代通道',
        'next_tz': '世界之石要塞',
        'next_refresh': '2025-11-18 17:00:00',  # 这个字段应该被忽略
        'elapsed_time': 1.2,
        'current_url': 'https://example.com/tz',
        'screenshot_count': 1
    }
    
    # 第一次调用
    print("\n第一次调用save_results_with_timestamp...")
    filename1 = FileManager.save_results_with_timestamp(test_data1)
    if filename1:
        print(f"✓ 第一次保存成功: {filename1}")
    else:
        print("✗ 第一次保存失败")
        return False
    
    # 第二次调用（累积保存）
    print("\n第二次调用save_results_with_timestamp（累积保存）...")
    filename2 = FileManager.save_results_with_timestamp(test_data2)
    if filename2:
        print(f"✓ 第二次保存成功: {filename2}")
        # 验证两个保存使用的是同一个文件
        if filename1 == filename2:
            print(f"✓ 验证通过: 两次保存使用同一个文件")
        else:
            print(f"✗ 验证失败: 两次保存使用不同的文件")
            return False
    else:
        print("✗ 第二次保存失败")
        return False
    
    # 检查文件内容
    print(f"\n验证文件内容: {filename1}")
    import yaml
    try:
        with open(filename1, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
        
        # 验证根节点
        if "TZResults" not in data:
            print(f"✗ 验证失败: 未找到'TZResults'根节点")
            return False
        print(f"✓ 验证通过: 找到'TZResults'根节点")
        
        # 验证是否有两条记录
        if len(data["TZResults"]) != 2:
            print(f"✗ 验证失败: 记录数量不正确，应为2，实际为{len(data['TZResults'])}")
            return False
        print(f"✓ 验证通过: 成功保存了2条记录")
        
        # 验证记录1的key是否为英文且不包含next_refresh
        record1 = data["TZResults"][0]
        expected_keys = ['CrawlTime', 'CurrentTZ', 'NextTZ', 'ElapsedTime', 'CurrentURL', 'ScreenshotCount', 'Status']
        actual_keys = list(record1.keys())
        
        # 检查所有预期的key是否存在
        missing_keys = set(expected_keys) - set(actual_keys)
        if missing_keys:
            print(f"✗ 验证失败: 缺少key: {missing_keys}")
            return False
        
        # 检查是否有额外的key（特别是next_refresh相关的）
        extra_keys = set(actual_keys) - set(expected_keys)
        if extra_keys:
            print(f"✗ 验证失败: 存在额外的key: {extra_keys}")
            return False
        
        print(f"✓ 验证通过: 记录1的key正确且不包含next_refresh字段")
        
        # 验证记录2
        record2 = data["TZResults"][1]
        if list(record2.keys()) != expected_keys:
            print(f"✗ 验证失败: 记录2的key不正确")
            return False
        print(f"✓ 验证通过: 记录2的key正确且不包含next_refresh字段")
        
        print("\n✓✓✓ 所有验证通过！单一YAML文件保存功能工作正常。")
        return True
        
    except Exception as e:
        print(f"✗ 验证失败: 读取或解析YAML文件时出错: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_single_yaml_save()
    sys.exit(0 if success else 1)