#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书内容生态分析工具
使用DeepSeek API和黄金五维框架分析小红书笔记数据
"""

import os
import csv
import json
import requests
from typing import List, Dict, Any
from dotenv import load_dotenv

class XiaohongshuContentAnalyzer:
    """小红书内容分析器"""
    
    def __init__(self):
        """初始化分析器"""
        # 加载环境变量
        load_dotenv()
        self.api_key = os.getenv('ds-api-key')
        if not self.api_key:
            raise ValueError("未找到DeepSeek API密钥，请检查.env文件")
        
        self.api_url = "https://api.deepseek.com/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        print("🤖 小红书内容生态分析工具已启动")
        print(f"🔑 API密钥已加载: {self.api_key[:10]}...")
    
    def load_prompt_template(self, prompt_file: str) -> str:
        """加载提示词模板"""
        try:
            with open(prompt_file, 'r', encoding='utf-8') as f:
                prompt_content = f.read()
            print(f"📄 已加载提示词模板: {prompt_file}")
            return prompt_content
        except FileNotFoundError:
            raise FileNotFoundError(f"提示词文件未找到: {prompt_file}")
        except Exception as e:
            raise Exception(f"加载提示词文件失败: {e}")
    
    def load_csv_data(self, csv_file: str) -> List[Dict[str, Any]]:
        """加载CSV数据"""
        try:
            data = []
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    data.append(row)
            print(f"📊 已加载CSV数据: {len(data)} 条记录")
            return data
        except FileNotFoundError:
            raise FileNotFoundError(f"CSV文件未找到: {csv_file}")
        except Exception as e:
            raise Exception(f"加载CSV文件失败: {e}")
    
    def format_notes_data(self, notes_data: List[Dict[str, Any]]) -> str:
        """格式化笔记数据为分析文本"""
        formatted_text = "\n=== 小红书笔记数据 ===\n\n"
        
        for i, note in enumerate(notes_data, 1):
            title = note.get('标题', '未知标题')
            likes = note.get('点赞数', '0')
            content = note.get('标题正文', '无内容')
            
            formatted_text += f"【笔记 {i}】\n"
            formatted_text += f"标题: {title}\n"
            formatted_text += f"点赞数: {likes}\n"
            formatted_text += f"正文内容: {content}\n"
            formatted_text += "-" * 50 + "\n\n"
        
        return formatted_text
    
    def call_deepseek_api(self, prompt: str, notes_data: str) -> str:
        """调用DeepSeek API进行分析"""
        # 构建完整的分析请求
        full_prompt = prompt.replace(
            "**【在这里替换成你的关键词，例如：留学申请】**", 
            "西北民族大学"
        )
        
        # 添加实际数据
        analysis_request = f"""{full_prompt}

请基于以下实际的小红书笔记数据进行分析：

{notes_data}

请严格按照黄金五维框架（账号定位、选题方向、内容形态、爆款逻辑、用户互动）对"西北民族大学"这个关键词进行深入分析。"""
        
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {
                    "role": "user",
                    "content": analysis_request
                }
            ],
            "max_tokens": 4000,
            "temperature": 0.7
        }
        
        try:
            print("🔄 正在调用DeepSeek API进行分析...")
            response = requests.post(
                self.api_url, 
                headers=self.headers, 
                json=payload,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                analysis_result = result['choices'][0]['message']['content']
                print("✅ API调用成功，分析完成")
                return analysis_result
            else:
                error_msg = f"API调用失败，状态码: {response.status_code}, 响应: {response.text}"
                print(f"❌ {error_msg}")
                raise Exception(error_msg)
                
        except requests.exceptions.Timeout:
            raise Exception("API调用超时，请稍后重试")
        except requests.exceptions.RequestException as e:
            raise Exception(f"API请求异常: {e}")
        except Exception as e:
            raise Exception(f"API调用失败: {e}")
    
    def save_analysis_result(self, analysis_result: str, output_file: str):
        """保存分析结果"""
        try:
            import datetime
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write("# 小红书内容生态分析报告\n\n")
                f.write("## 分析关键词: 西北民族大学\n\n")
                f.write("## 分析时间: " + str(datetime.datetime.now()) + "\n\n")
                f.write("---\n\n")
                f.write(analysis_result)
            
            print(f"💾 分析结果已保存到: {output_file}")
        except Exception as e:
            raise Exception(f"保存分析结果失败: {e}")
    
    def run_analysis(self, prompt_file: str, csv_file: str, output_file: str = None):
        """运行完整的分析流程"""
        try:
            print("\n🚀 开始小红书内容生态分析...\n")
            
            # 1. 加载提示词模板
            prompt_template = self.load_prompt_template(prompt_file)
            
            # 2. 加载CSV数据
            notes_data = self.load_csv_data(csv_file)
            
            # 3. 格式化数据
            formatted_notes = self.format_notes_data(notes_data)
            
            # 4. 调用API进行分析
            analysis_result = self.call_deepseek_api(prompt_template, formatted_notes)
            
            # 5. 显示分析结果
            print("\n" + "=" * 80)
            print("📊 小红书内容生态分析报告")
            print("=" * 80)
            print(analysis_result)
            print("=" * 80)
            
            # 6. 保存结果（如果指定了输出文件）
            if output_file:
                self.save_analysis_result(analysis_result, output_file)
            
            print("\n✅ 分析完成！")
            return analysis_result
            
        except Exception as e:
            print(f"❌ 分析过程中出现错误: {e}")
            raise

def main():
    """主函数"""
    try:
        # 初始化分析器
        analyzer = XiaohongshuContentAnalyzer()
        
        # 设置文件路径
        prompt_file = "C-CA-prompt.md"
        csv_file = "xiaohongshu_西北民族大学_top10.csv"
        output_file = "xiaohongshu_analysis_report.md"
        
        # 运行分析
        analyzer.run_analysis(
            prompt_file=prompt_file,
            csv_file=csv_file,
            output_file=output_file
        )
        
    except KeyboardInterrupt:
        print("\n⚠️ 用户中断了分析过程")
    except Exception as e:
        print(f"\n❌ 程序执行失败: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())