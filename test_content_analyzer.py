#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书内容分析器测试脚本
"""

import os
import sys
from xiaohongshu_content_analyzer import XiaohongshuContentAnalyzer

def test_analyzer():
    """测试分析器功能"""
    print("🧪 开始测试小红书内容分析器...\n")
    
    tests_passed = 0
    total_tests = 5
    
    try:
        # 测试1: 初始化分析器
        print("🔍 测试 1: 初始化分析器")
        analyzer = XiaohongshuContentAnalyzer()
        print("✅ 分析器初始化成功")
        tests_passed += 1
        
        # 测试2: 加载提示词文件
        print("\n🔍 测试 2: 加载提示词文件")
        prompt_file = "C-CA-prompt.md"
        if os.path.exists(prompt_file):
            prompt_content = analyzer.load_prompt_template(prompt_file)
            if "黄金五维框架" in prompt_content:
                print("✅ 提示词文件加载成功，包含黄金五维框架")
                tests_passed += 1
            else:
                print("❌ 提示词文件内容不完整")
        else:
            print(f"❌ 提示词文件不存在: {prompt_file}")
        
        # 测试3: 加载CSV数据
        print("\n🔍 测试 3: 加载CSV数据")
        csv_file = "xiaohongshu_西北民族大学_top10.csv"
        if os.path.exists(csv_file):
            csv_data = analyzer.load_csv_data(csv_file)
            if len(csv_data) > 0:
                print(f"✅ CSV数据加载成功，共 {len(csv_data)} 条记录")
                tests_passed += 1
            else:
                print("❌ CSV文件为空")
        else:
            print(f"❌ CSV文件不存在: {csv_file}")
        
        # 测试4: 数据格式化
        print("\n🔍 测试 4: 数据格式化")
        if 'csv_data' in locals():
            formatted_data = analyzer.format_notes_data(csv_data)
            if "【笔记 1】" in formatted_data and "西北民族大学" in formatted_data:
                print("✅ 数据格式化成功")
                tests_passed += 1
            else:
                print("❌ 数据格式化失败")
        else:
            print("❌ 无法测试数据格式化，CSV数据未加载")
        
        # 测试5: 检查输出文件
        print("\n🔍 测试 5: 检查分析报告文件")
        report_file = "xiaohongshu_analysis_report.md"
        if os.path.exists(report_file):
            with open(report_file, 'r', encoding='utf-8') as f:
                report_content = f.read()
            if "黄金五维框架" in report_content and "西北民族大学" in report_content:
                print("✅ 分析报告文件存在且内容完整")
                tests_passed += 1
            else:
                print("❌ 分析报告文件内容不完整")
        else:
            print(f"❌ 分析报告文件不存在: {report_file}")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {e}")
    
    # 输出测试结果
    print("\n" + "=" * 60)
    print(f"📊 测试结果: {tests_passed}/{total_tests} 通过")
    
    if tests_passed == total_tests:
        print("🎉 所有测试通过！内容分析器功能正常")
        print("\n🚀 可以使用以下命令运行分析:")
        print("   python xiaohongshu_content_analyzer.py")
    else:
        print(f"⚠️ {total_tests - tests_passed} 个测试失败，请检查相关文件和配置")
    
    print("\n📁 相关文件:")
    files_to_check = [
        "xiaohongshu_content_analyzer.py",
        "C-CA-prompt.md", 
        "xiaohongshu_西北民族大学_top10.csv",
        "xiaohongshu_analysis_report.md",
        ".env"
    ]
    
    for file in files_to_check:
        if os.path.exists(file):
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} (缺失)")
    
    return tests_passed == total_tests

def main():
    """主函数"""
    try:
        success = test_analyzer()
        return 0 if success else 1
    except KeyboardInterrupt:
        print("\n⚠️ 测试被用户中断")
        return 1
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        return 1

if __name__ == "__main__":
    exit(main())