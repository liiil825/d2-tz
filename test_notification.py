import logging
from utils.notification_utils import NotificationUtils

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# 测试通知功能
def test_notification_system():
    print("===== 测试系统通知功能 =====")
    notification_utils = NotificationUtils()
    
    # 测试基本通知
    print("测试基本通知...")
    notification_utils.send_notification("测试通知", "这是一条测试通知消息", duration=5)
    
    print("\n===== 测试优质TZ判断逻辑 =====")
    
    # 测试用例：优质TZ
    test_cases = [
        # 应该匹配的优质TZ
        ("神秘的奶牛关", True),
        ("深坑", True),
        ("混沌避难所", True),
        ("塔拉夏的古墓", True),
        ("大教堂", True),
        ("地下墓穴", True),
        ("世界之石要塞", True),
        ("毁灭的王座", True),
        ("大教堂 / 地下墓穴", True),
        ("世界之石要塞 / 毁灭的王座", True),
        # 不应该匹配的TZ
        ("神秘避难所", False),
        ("下水道", False),
        ("遗忘之塔", False),
        ("监牢", False),
        (None, False),
        ("", False)
    ]
    
    passed = 0
    failed = 0
    
    for tz_name, expected in test_cases:
        result = notification_utils.is_high_quality_tz(tz_name)
        status = "通过" if result == expected else "失败"
        if result == expected:
            passed += 1
        else:
            failed += 1
        print(f"测试: '{tz_name}' - 期望: {expected}, 实际: {result} - {status}")
    
    print(f"\n测试结果: 通过 {passed}, 失败 {failed}")
    
    # 测试完整的检查和通知流程
    print("\n===== 测试检查和通知流程 =====")
    print("测试场景1: 当前是优质TZ，下一个不是")
    notification_utils.check_and_notify_high_quality_tz("混沌避难所", "下水道")
    
    print("\n测试场景2: 下一个是优质TZ，当前不是")
    notification_utils.check_and_notify_high_quality_tz("下水道", "神秘的奶牛关")
    
    print("\n测试场景3: 两个都是优质TZ")
    notification_utils.check_and_notify_high_quality_tz("深坑", "大教堂 / 地下墓穴")
    
    print("\n测试场景4: 两个都不是优质TZ")
    notification_utils.check_and_notify_high_quality_tz("下水道", "遗忘之塔")
    
    print("\n测试完成！请查看系统通知和日志输出")

if __name__ == "__main__":
    test_notification_system()