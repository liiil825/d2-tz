import os
import logging
import yaml
import json
from datetime import datetime
from config.settings import CrawlerSettings

class FileManager:
    """文件管理器"""
    
    @staticmethod
    def save_results(results):
        """保存爬取结果到文件，根据配置选择保存格式"""
        if not results:
            return None
            
        try:
            # 获取配置
            settings = CrawlerSettings()
            save_format = settings.get_save_format()
            
            # 确保结果目录存在
            os.makedirs('results', exist_ok=True)
            
            # 根据配置选择保存方式
            if save_format.lower() == 'json':
                return FileManager._save_results_as_json(results)
            else:
                return FileManager._save_results_as_text(results)
                
        except Exception as e:
            logging.error(f"保存结果失败: {str(e)}")
            return None
    
    @staticmethod
    def _save_results_as_text(results):
        """以文本格式保存爬取结果"""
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
        
        logging.info(f"文本结果已保存到: {filename}")
        return filename
    
    @staticmethod
    def _save_results_as_json(results):
        """以JSON格式保存爬取结果"""
        filename = "results/tz_latest_result.json"
        
        # 准备JSON数据
        json_data = {
            "crawl_time": results.get('crawl_time', 'N/A'),
            "current_tz": results.get('current_tz', '无法获取'),
            "next_tz": results.get('next_tz', '无法获取'),
            "current_time": results.get('current_time', '无法获取'),
            "next_time": results.get('next_time', '无法获取'),
            "elapsed_time": results.get('elapsed_time', 'N/A'),
            "screenshot_count": results.get('screenshot_count', 0),
            "current_url": results.get('current_url', 'N/A'),
            "next_refresh": results.get('next_refresh', '无法获取'),
            "status": "成功获取恐怖地带信息" if results.get('current_tz') else "未能获取恐怖地带信息"
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, ensure_ascii=False, indent=2)
        
        logging.info(f"JSON结果已保存到: {filename}")
        return filename

    @staticmethod
    def save_results_with_timestamp(results):
        """根据配置保存爬取结果到累积文件（YAML或JSON）"""
        if not results:
            return None
            
        try:
            # 获取配置
            settings = CrawlerSettings()
            save_format = settings.get_save_format()
            
            os.makedirs('results', exist_ok=True)
            
            # 根据配置选择保存格式
            if save_format.lower() == 'json':
                return FileManager._save_results_with_timestamp_as_json(results)
            else:
                return FileManager._save_results_with_timestamp_as_yaml(results)
                
        except Exception as e:
            logging.error(f"保存结果失败: {str(e)}")
            return None
    
    @staticmethod
    def _save_results_with_timestamp_as_yaml(results):
        """以YAML格式保存累积爬取结果"""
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
        
        # 准备新记录（英文key）
        new_record = {
            "CrawlTime": results.get('crawl_time', 'N/A'),
            "CurrentTime": results.get('current_time', 'N/A'),
            "CurrentTZ": results.get('current_tz', 'N/A'),
            "NextTime": results.get('next_time', 'N/A'),
            "NextTZ": results.get('next_tz', 'N/A'),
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
        
        logging.info(f"YAML累积结果已保存到: {filename}")
        return filename
    
    @staticmethod
    def _save_results_with_timestamp_as_json(results):
        """以JSON格式保存累积爬取结果"""
        filename = "results/tz_results.json"
        
        # 尝试读取现有数据
        all_results = []
        if os.path.exists(filename):
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    existing_data = json.load(f)
                    if existing_data and "TZResults" in existing_data:
                        all_results = existing_data["TZResults"]
            except Exception as read_error:
                logging.warning(f"读取现有结果文件失败: {str(read_error)}，将创建新文件")
        
        # 准备新记录
        new_record = {
            "CrawlTime": results.get('crawl_time', 'N/A'),
            "CurrentTime": results.get('current_time', 'N/A'),
            "CurrentTZ": results.get('current_tz', 'N/A'),
            "NextTime": results.get('next_time', 'N/A'),
            "NextTZ": results.get('next_tz', 'N/A'),
            "ElapsedTime": f"{results.get('elapsed_time', 'N/A')} seconds",
            "CurrentURL": results.get('current_url', 'N/A'),
            "ScreenshotCount": results.get('screenshot_count', 0),
            "Status": "Successfully" if results.get('current_tz') else "Failed to obtain Terror Zone information, please check logs and screenshots for debugging"
        }
        
        # 添加新记录到列表
        all_results.append(new_record)
        
        # 保存所有记录到单一文件
        json_data = {
            "TZResults": all_results
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, ensure_ascii=False, indent=2)
        
        logging.info(f"JSON累积结果已保存到: {filename}")
        return filename