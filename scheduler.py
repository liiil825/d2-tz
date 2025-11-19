import schedule
import time
import subprocess
import logging
import os
import sys
import traceback

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("scheduler.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def run_main():
    """执行main.py的函数"""
    try:
        logger.info("开始执行main.py")
        # 获取当前脚本所在目录
        script_dir = os.path.dirname(os.path.abspath(__file__))
        # 构建main.py的完整路径
        main_path = os.path.join(script_dir, "main.py")
        
        # 执行main.py
        result = subprocess.run([sys.executable, main_path], 
                              capture_output=True, 
                              text=True, 
                              timeout=300)  # 设置5分钟超时
        
        if result.returncode == 0:
            logger.info("main.py执行成功")
            if result.stdout:
                logger.info(f"main.py输出: {result.stdout.strip()}")
        else:
            logger.error(f"main.py执行失败，返回码: {result.returncode}")
            if result.stderr:
                logger.error(f"错误信息: {result.stderr.strip()}")
    except subprocess.TimeoutExpired:
        logger.error("main.py执行超时")
    except Exception as e:
        logger.error(f"执行main.py时发生异常: {str(e)}")
        logger.debug(traceback.format_exc())

def is_windows_service():
    """检查是否作为Windows服务运行"""
    # 这个函数可以通过更复杂的方式检测是否作为服务运行
    # 简单起见，这里只是一个标识
    return False

if __name__ == "__main__":
    logger.info("定时任务调度器启动")
    
    # 立即执行一次main.py
    logger.info("立即执行首次任务")
    run_main()
    
    # 设置每小时02分执行一次
    logger.info("设置定时任务: 每小时02分执行")
    schedule.every().hour.at(":02").do(run_main)
    
    # 保持脚本持续运行，即使遇到异常也能恢复
    logger.info("定时任务调度器进入主循环")
    logger.info("提示：在Windows命令行中按Ctrl+C可以停止程序")
    logger.info("如果需要在后台持续运行，请参考以下方法：")
    logger.info("1. 使用Python的win32serviceutil模块将其注册为Windows服务")
    logger.info("2. 使用nssm工具将Python脚本包装为Windows服务")
    logger.info("3. 简单方法：使用'pythonw scheduler.py'命令在无窗口模式下运行")
    
    consecutive_errors = 0
    max_consecutive_errors = 10
    
    try:
        while True:
            try:
                # 检查是否有待执行的任务
                schedule.run_pending()
                # 每10秒检查一次，减少CPU使用率
                time.sleep(10)
                # 重置连续错误计数
                consecutive_errors = 0
            except Exception as e:
                consecutive_errors += 1
                logger.error(f"调度器循环中发生异常: {str(e)}")
                logger.debug(traceback.format_exc())
                
                # 如果连续错误过多，可能需要终止
                if consecutive_errors >= max_consecutive_errors:
                    logger.critical(f"连续发生{max_consecutive_errors}次错误，调度器终止")
                    break
                
                # 等待一段时间后继续尝试
                wait_time = min(consecutive_errors * 5, 60)  # 递增等待时间，最长60秒
                logger.info(f"{wait_time}秒后重新尝试...")
                time.sleep(wait_time)
    except KeyboardInterrupt:
        logger.info("定时任务调度器被用户中断")
    except SystemExit:
        logger.info("定时任务调度器被系统命令终止")
    finally:
        logger.info("定时任务调度器已停止")