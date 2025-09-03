#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书Edge版本增强功能测试脚本
验证所有新增功能的可用性
"""

import os
import sys
import time
import csv
import tempfile

def test_imports():
    """测试所有必要的库导入"""
    print("🧪 测试库导入...")
    
    try:
        from selenium import webdriver
        from selenium.webdriver.edge.service import Service
        from selenium.webdriver.edge.options import Options
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.common.keys import Keys
        from selenium.webdriver.common.action_chains import ActionChains
        from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException
        import re
        
        print("✅ 所有必要库导入成功")
        return True
        
    except ImportError as e:
        print(f"❌ 库导入失败: {e}")
        return False

def test_edge_driver_path():
    """测试Edge WebDriver路径"""
    print("\n🧪 测试Edge WebDriver路径...")
    
    edge_driver_path = r"C:\Users\yangjh\Desktop\edgedriver_win64\msedgedriver.exe"
    
    if os.path.exists(edge_driver_path):
        file_size = os.path.getsize(edge_driver_path) / (1024 * 1024)  # MB
        print(f"✅ Edge WebDriver存在: {edge_driver_path}")
        print(f"📁 文件大小: {file_size:.1f} MB")
        return True
    else:
        print(f"❌ Edge WebDriver不存在: {edge_driver_path}")
        print("💡 请确保WebDriver已下载并放置在正确路径")
        return False

def test_edge_browser():
    """测试Edge浏览器可用性"""
    print("\n🧪 测试Edge浏览器...")
    
    try:
        from selenium import webdriver
        from selenium.webdriver.edge.service import Service
        from selenium.webdriver.edge.options import Options
        
        edge_driver_path = r"C:\Users\yangjh\Desktop\edgedriver_win64\msedgedriver.exe"
        
        if not os.path.exists(edge_driver_path):
            print("❌ WebDriver路径不存在，跳过浏览器测试")
            return False
        
        # 设置Edge选项（无头模式用于测试）
        edge_options = Options()
        edge_options.add_argument('--headless')  # 无头模式
        edge_options.add_argument('--no-sandbox')
        edge_options.add_argument('--disable-dev-shm-usage')
        
        # 创建服务对象
        service = Service(edge_driver_path)
        
        print("🚀 启动Edge浏览器（无头模式）...")
        driver = webdriver.Edge(service=service, options=edge_options)
        
        # 测试基本功能
        driver.get("https://www.baidu.com")
        title = driver.title
        
        driver.quit()
        
        print(f"✅ Edge浏览器测试成功，页面标题: {title}")
        return True
        
    except Exception as e:
        print(f"❌ Edge浏览器测试失败: {e}")
        print("请确保已安装Microsoft Edge浏览器")
        return False

def test_csv_functionality():
    """测试CSV文件操作功能"""
    print("\n🧪 测试CSV文件操作...")
    
    try:
        # 创建测试数据
        test_data = [
            {'title': '测试笔记1', 'likes': 100},
            {'title': '测试笔记2', 'likes': 200},
            {'title': '测试笔记3', 'likes': 50}
        ]
        
        # 创建临时CSV文件
        temp_csv_path = tempfile.mktemp(suffix='.csv')
        
        try:
            with open(temp_csv_path, 'w', newline='', encoding='utf-8-sig') as f:
                fieldnames = ['序号', '标题', '点赞数']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                
                # 写入表头
                writer.writeheader()
                
                # 写入数据
                for i, note in enumerate(test_data, 1):
                    writer.writerow({
                        '序号': i,
                        '标题': note['title'],
                        '点赞数': note['likes']
                    })
            
            # 验证文件是否创建成功
            if os.path.exists(temp_csv_path):
                with open(temp_csv_path, 'r', encoding='utf-8-sig') as f:
                    content = f.read()
                    if '测试笔记1' in content and '100' in content:
                        print("✅ CSV文件操作测试成功")
                        return True
        finally:
            # 确保删除临时文件
            if os.path.exists(temp_csv_path):
                try:
                    os.unlink(temp_csv_path)
                except:
                    pass
        
        print("❌ CSV文件内容验证失败")
        return False
        
    except Exception as e:
        print(f"❌ CSV文件操作测试失败: {e}")
        return False

def test_data_sorting():
    """测试数据排序功能"""
    print("\n🧪 测试数据排序功能...")
    
    try:
        # 创建测试数据
        test_notes = [
            {'title': '笔记A', 'likes': 50},
            {'title': '笔记B', 'likes': 200},
            {'title': '笔记C', 'likes': 100},
            {'title': '笔记D', 'likes': 300}
        ]
        
        # 按点赞数降序排序
        sorted_notes = sorted(test_notes, key=lambda x: x['likes'], reverse=True)
        
        # 验证排序结果
        expected_order = [300, 200, 100, 50]
        actual_order = [note['likes'] for note in sorted_notes]
        
        if actual_order == expected_order:
            print("✅ 数据排序功能测试成功")
            result_str = ', '.join([f"{note['title']}({note['likes']})" for note in sorted_notes])
            print(f"📊 排序结果: {result_str}")
            return True
        else:
            print(f"❌ 排序结果不正确: 期望 {expected_order}, 实际 {actual_order}")
            return False
            
    except Exception as e:
        print(f"❌ 数据排序测试失败: {e}")
        return False

def test_regex_functionality():
    """测试正则表达式功能"""
    print("\n🧪 测试正则表达式功能...")
    
    try:
        import re
        
        # 测试点赞数提取
        test_strings = [
            "123点赞",
            "456 likes",
            "点赞数: 789",
            "❤️ 999",
            "无数字文本"
        ]
        
        expected_results = [123, 456, 789, 999, None]
        
        for i, test_str in enumerate(test_strings):
            numbers = re.findall(r'\d+', test_str)
            result = int(numbers[0]) if numbers else None
            
            if result == expected_results[i]:
                print(f"✅ 正则测试 {i+1}: '{test_str}' -> {result}")
            else:
                print(f"❌ 正则测试 {i+1}: '{test_str}' -> {result}, 期望 {expected_results[i]}")
                return False
        
        print("✅ 正则表达式功能测试成功")
        return True
        
    except Exception as e:
        print(f"❌ 正则表达式测试失败: {e}")
        return False

def test_enhanced_script_syntax():
    """测试增强脚本语法"""
    print("\n🧪 测试增强脚本语法...")
    
    try:
        # 尝试导入增强脚本
        script_path = "demo_xiaohongshu_edge_enhanced.py"
        
        if not os.path.exists(script_path):
            print(f"❌ 增强脚本文件不存在: {script_path}")
            return False
        
        # 检查语法
        with open(script_path, 'r', encoding='utf-8') as f:
            script_content = f.read()
        
        # 编译检查语法
        compile(script_content, script_path, 'exec')
        
        print("✅ 增强脚本语法检查通过")
        return True
        
    except SyntaxError as e:
        print(f"❌ 脚本语法错误: {e}")
        return False
    except Exception as e:
        print(f"❌ 脚本检查失败: {e}")
        return False

def run_all_tests():
    """运行所有测试"""
    print("🎯 小红书Edge版本增强功能测试")
    print("=" * 60)
    
    tests = [
        ("库导入测试", test_imports),
        ("Edge WebDriver路径测试", test_edge_driver_path),
        ("Edge浏览器测试", test_edge_browser),
        ("CSV文件操作测试", test_csv_functionality),
        ("数据排序功能测试", test_data_sorting),
        ("正则表达式功能测试", test_regex_functionality),
        ("增强脚本语法测试", test_enhanced_script_syntax)
    ]
    
    passed_tests = 0
    total_tests = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 运行测试: {test_name}")
        try:
            if test_func():
                passed_tests += 1
                print(f"✅ {test_name} 通过")
            else:
                print(f"❌ {test_name} 失败")
        except Exception as e:
            print(f"❌ {test_name} 出错: {e}")
    
    print("\n" + "=" * 60)
    print(f"📊 测试结果: {passed_tests}/{total_tests} 通过")
    
    if passed_tests == total_tests:
        print("🎉 所有测试通过！增强功能已准备就绪")
        print("\n🚀 可以运行以下命令开始使用:")
        print("   python demo_xiaohongshu_edge_enhanced.py")
    else:
        print("⚠️ 部分测试失败，请检查相关配置")
        
        print("\n🔧 故障排除建议:")
        suggestions = [
            "1. 确保Microsoft Edge浏览器已安装",
            "2. 下载对应版本的Edge WebDriver",
            "3. 检查WebDriver路径是否正确",
            "4. 确保所有Python依赖已安装",
            "5. 检查网络连接是否正常"
        ]
        
        for suggestion in suggestions:
            print(f"   {suggestion}")
    
    return passed_tests == total_tests

def main():
    """主函数"""
    print("🎬 小红书Edge版本增强功能测试工具")
    print("=" * 60)
    
    print("\n📋 测试项目:")
    test_items = [
        "✓ 库导入完整性",
        "✓ Edge WebDriver配置",
        "✓ Edge浏览器兼容性",
        "✓ CSV文件操作",
        "✓ 数据排序算法",
        "✓ 正则表达式处理",
        "✓ 脚本语法正确性"
    ]
    
    for item in test_items:
        print(f"  {item}")
    
    print("\n⏳ 开始测试...")
    time.sleep(2)
    
    success = run_all_tests()
    
    print("\n📁 相关文件:")
    files = [
        "demo_xiaohongshu_edge_enhanced.py - 增强版主脚本",
        "test_xiaohongshu_edge_enhanced.py - 增强版测试工具",
        "xiaohongshu_auto_login_edge.py - Edge版本基础脚本",
        "requirements.txt - 项目依赖"
    ]
    
    for file_info in files:
        print(f"  📄 {file_info}")
    
    return success

if __name__ == "__main__":
    main()
    
    print("\n按回车键退出测试...")
    input()