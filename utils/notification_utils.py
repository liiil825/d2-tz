import logging
import platform

class NotificationUtils:
    """系统通知工具类"""
    
    # 优质恐怖地带列表
    HIGH_QUALITY_TZ_LIST = [
        "神秘的奶牛关",
        "深坑",
        "混沌避难所",
        "塔拉夏的古墓",
        "大教堂 / 地下墓穴",
        "世界之石要塞 / 毁灭的王座"
    ]
    
    def __init__(self):
        self.toaster = None
        self.is_windows = platform.system() == 'Windows'
        self._initialize_notifier()
    
    def _initialize_notifier(self):
        """初始化通知器"""
        if self.is_windows:
            try:
                from win10toast import ToastNotifier
                self.toaster = ToastNotifier()
                logging.info("Windows通知器初始化成功")
            except ImportError:
                logging.warning("未找到win10toast模块，请运行 'pip install win10toast' 进行安装")
                self.toaster = None
            except Exception as e:
                logging.error(f"Windows通知器初始化失败: {str(e)}")
                self.toaster = None
        else:
            logging.warning(f"当前平台 {platform.system()} 暂不支持系统通知功能")
    
    def send_notification(self, title, message, duration=5):
        """
        发送系统通知
        
        Args:
            title: 通知标题
            message: 通知内容
            duration: 通知显示时长（秒）
            
        Returns:
            bool: 通知发送是否成功
        """
        try:
            if self.is_windows and self.toaster:
                result = self.toaster.show_toast(
                    title,
                    message,
                    duration=duration,
                    threaded=True  # 使用线程发送通知，避免阻塞
                )
                logging.info(f"Windows通知发送: {title} - {message}")
                return result
            else:
                logging.warning("无法发送系统通知，通知器未初始化或平台不支持")
                # 如果无法发送系统通知，记录到日志
                logging.info(f"[通知内容] 标题: {title}, 内容: {message}")
                return False
        except Exception as e:
            logging.error(f"发送通知时出错: {str(e)}")
            return False
    
    def is_high_quality_tz(self, tz_name):
        """
        判断是否为优质恐怖地带
        
        Args:
            tz_name: 恐怖地带名称
            
        Returns:
            bool: 是否为优质恐怖地带
        """
        if not tz_name:
            return False
            
        # 转换为小写进行比较，提高匹配成功率
        tz_name_lower = tz_name.lower().strip()
        
        # 检查是否包含优质TZ列表中的任何一个元素
        for high_quality_tz in self.HIGH_QUALITY_TZ_LIST:
            # 处理包含斜杠的情况，分别检查每个部分
            parts = high_quality_tz.split(" / ")
            for part in parts:
                if part.lower().strip() in tz_name_lower:
                    logging.info(f"识别到优质恐怖地带: {tz_name} (匹配: {part})")
                    return True
            # 也检查完整名称匹配
            if high_quality_tz.lower().strip() in tz_name_lower:
                logging.info(f"识别到优质恐怖地带: {tz_name} (匹配: {high_quality_tz})")
                return True
        
        return False
    
    def send_tz_notification(self, tz_name, is_current=True):
        """
        发送恐怖地带特定通知
        
        Args:
            tz_name: 恐怖地带名称
            is_current: 是否为当前恐怖地带（True）或下一个（False）
            
        Returns:
            bool: 通知发送是否成功
        """
        if is_current:
            title = "发现优质当前恐怖地带！"
            message = f"当前恐怖地带：{tz_name}\n请及时前往！"
        else:
            title = "优质下一个恐怖地带预告"
            message = f"下一个恐怖地带：{tz_name}\n请提前准备！"
            
        return self.send_notification(title, message, duration=10)  # 优质TZ通知显示更长时间
    
    def check_and_notify_high_quality_tz(self, current_tz, next_tz):
        """
        检查并通知优质恐怖地带
        
        Args:
            current_tz: 当前恐怖地带
            next_tz: 下一个恐怖地带
            
        Returns:
            dict: 包含通知状态的字典
        """
        notification_status = {
            'current_tz_notified': False,
            'next_tz_notified': False
        }
        
        # 检查当前恐怖地带
        if current_tz and self.is_high_quality_tz(current_tz):
            logging.info(f"当前恐怖地带 '{current_tz}' 是优质地带，发送通知")
            notification_status['current_tz_notified'] = self.send_tz_notification(current_tz, is_current=True)
        
        # 检查下一个恐怖地带
        if next_tz and self.is_high_quality_tz(next_tz):
            logging.info(f"下一个恐怖地带 '{next_tz}' 是优质地带，发送通知")
            notification_status['next_tz_notified'] = self.send_tz_notification(next_tz, is_current=False)
        
        # 如果没有发送任何通知，记录一下
        if not notification_status['current_tz_notified'] and not notification_status['next_tz_notified']:
            logging.info("当前和下一个恐怖地带都不是优质地带")
        
        return notification_status