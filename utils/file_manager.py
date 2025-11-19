import os
import logging
import yaml
from datetime import datetime

class FileManager:
    """文件管理器"""
    
    @staticmethod
    def save_results(results):
        """保存爬取结果到文件，使用固定文件名"""
        if not results:
            return None
            
        try:
            # 确保结果目录存在
            os.makedirs('results', exist_ok=True)
            
            # 使用固定文件名，每次覆盖
            filename = "results/tz_latest_result.txt"
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("===== 恐怖地带爬取结果 =====\n")
                f.write(f"爬取时间: {results.get('crawl_time', 'N/A')}\n")
                f.write(f"当前恐怖地带: {results.get('current_tz', '无法获取')}\n")
                f.write(f"下一个恐怖地带: {results.get('next_tz', '无法获取')}\n")
                f.write(f"当前时间: {results.get('current_time', '无法获取')}\n")
                f.write(f"下一时间: {results.get('next_time', '无法获取')}\n")
                f.write(f"耗时: {results.get('elapsed_time', 'N/A')}秒\n")
                f.write(f"截图数量: {results.get('screenshot_count', 0)}\n")
                
                # 添加状态摘要
                if results.get('current_tz'):
                    f.write("\n状态: 成功获取恐怖地带信息\n")
                else:
                    f.write("\n状态: 未能获取恐怖地带信息，请检查日志和截图进行调试\n")
            
            logging.info(f"结果已保存到: {filename}")
            return filename
        except Exception as e:
            logging.error(f"保存结果失败: {str(e)}")
            return None

    @staticmethod
    def save_results_with_timestamp(results):
        """保存爬取结果到单一YAML文件（累积所有记录）"""
        if not results:
            return None
            
        try:
            os.makedirs('results', exist_ok=True)
            
            # 使用固定文件名存储所有记录
            filename = "results/tz_results.yaml"
            
            # 尝试读取现有数据
            all_results = []
            if os.path.exists(filename):
                try:
                    with open(filename, 'r', encoding='utf-8') as f:
                        existing_data = yaml.safe_load(f)
                        if existing_data and "TZResults" in existing_data:
                            all_results = existing_data["TZResults"]
                except Exception as read_error:
                    logging.warning(f"读取现有结果文件失败: {str(read_error)}，将创建新文件")
            
            # 准备新记录（英文key，移除下次刷新字段）
            new_record = {
                "CrawlTime": results.get('crawl_time', 'N/A'),
                "CurrentTZ": results.get('current_tz', 'N/A'),
                "NextTZ": results.get('next_tz', 'N/A'),
                "CurrentTime": results.get('current_time', 'N/A'),
                "NextTime": results.get('next_time', 'N/A'),
                "ElapsedTime": f"{results.get('elapsed_time', 'N/A')} seconds",
                "CurrentURL": results.get('current_url', 'N/A'),
                "ScreenshotCount": results.get('screenshot_count', 0),
                "Status": "Successfully" if results.get('current_tz') else "Failed to obtain Terror Zone information, please check logs and screenshots for debugging"
            }
            
            # 添加新记录到列表
            all_results.append(new_record)
            
            # 保存所有记录到单一文件
            yaml_data = {
                "TZResults": all_results
            }
            
            with open(filename, 'w', encoding='utf-8') as f:
                yaml.dump(yaml_data, f, default_flow_style=False, allow_unicode=True, sort_keys=False)
            
            logging.info(f"结果已累积保存到: {filename}")
            return filename
        except Exception as e:
            logging.error(f"保存结果失败: {str(e)}")
            return None