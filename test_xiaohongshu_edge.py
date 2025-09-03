#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书Edge版本自动登录脚本测试工具
用于验证Edge浏览器配置和脚本功能
"""

import os
import sys
import time
from pathlib import Path

def test_imports():
    """测试必要的库导入"""
    print("🔍 测试库导入...")
    try:
        import selenium
        from selenium import webdriver
        from selenium.webdriver.edge.service import Service
        from selenium.webdriver.edge.options import Options
        print(f"✅ Selenium版本: {selenium.__version__}")
        return True
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        return False

def test_edge_driver_path():
    """测试Edge WebDriver路径"""
    print("\n🔍 测试Edge WebDriver路径...")
    
    edge_driver_path = r"C:\Users\yangjh\Desktop\edgedriver_win64\msedgedriver.exe"
    
    if os.path.exists(edge_driver_path):
        print(f"✅ Edge WebDriver存在: {edge_driver_path}")
        
        # 检查文件大小
        file_size = os.path.getsize(edge_driver_path)
        print(f"📏 文件大小: {file_size / (1024*1024):.2f} MB")
        
        # 检查文件权限
        if os.access(edge_driver_path, os.X_OK):
            print("✅ 文件具有执行权限")
        else:
            print("⚠️  文件可能缺少执行权限")
        
        return True
    else:
        print(f"❌ Edge WebDriver不存在: {edge_driver_path}")
        print("\n💡 解决方案:")
        print("1. 访问 https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/")
        print("2. 下载与您的Edge浏览器版本匹配的WebDriver")
        print("3. 解压到指定路径: C:\\Users\\yangjh\\Desktop\\edgedriver_win64\\")
        print("4. 确保文件名为: msedgedriver.exe")
        return False

def test_edge_browser():
    """测试Edge浏览器可用性"""
    print("\n🔍 测试Edge浏览器...")
    
    # 常见Edge路径
    possible_paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Users\{}\AppData\Local\Microsoft\Edge\Application\msedge.exe".format(os.getenv('USERNAME', '')),
    ]
    
    edge_found = False
    for path in possible_paths:
        if os.path.exists(path):
            print(f"✅ 找到Edge浏览器: {path}")
            
            # 尝试获取版本信息
            try:
                import subprocess
                result = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=10)
                if result.returncode == 0:
                    version = result.stdout.strip()
                    print(f"📋 Edge版本: {version}")
                else:
                    print("⚠️  无法获取Edge版本信息")
            except Exception as e:
                print(f"⚠️  获取版本信息时出错: {e}")
            
            edge_found = True
            break
    
    if not edge_found:
        print("❌ 未找到Edge浏览器")
        print("\n💡 解决方案:")
        print("1. 从Microsoft官网下载并安装Edge浏览器")
        print("2. 确保Edge浏览器已正确安装")
        return False
    
    return True

def test_selenium_edge_basic():
    """测试Selenium Edge基本功能"""
    print("\n🔍 测试Selenium Edge基本功能...")
    
    try:
        from selenium import webdriver
        from selenium.webdriver.edge.service import Service
        from selenium.webdriver.edge.options import Options
        
        edge_driver_path = r"C:\Users\yangjh\Desktop\edgedriver_win64\msedgedriver.exe"
        
        if not os.path.exists(edge_driver_path):
            print("❌ Edge WebDriver不存在，跳过测试")
            return False
        
        # 设置Edge选项
        options = Options()
        options.add_argument('--headless')  # 无头模式测试
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        # 创建服务
        service = Service(executable_path=edge_driver_path)
        
        # 尝试创建驱动（无头模式，快速测试）
        print("🚀 尝试启动Edge WebDriver（无头模式）...")
        driver = webdriver.Edge(service=service, options=options)
        
        # 简单测试
        driver.get("https://www.baidu.com")
        title = driver.title
        print(f"✅ 成功访问网页，标题: {title}")
        
        driver.quit()
        print("✅ Selenium Edge基本功能正常")
        return True
        
    except Exception as e:
        print(f"❌ Selenium Edge测试失败: {e}")
        
        # 提供详细的错误分析
        error_str = str(e).lower()
        if "cannot find edge binary" in error_str:
            print("💡 错误分析: 未找到Edge浏览器可执行文件")
        elif "webdriver" in error_str:
            print("💡 错误分析: WebDriver相关问题")
        elif "permission" in error_str:
            print("💡 错误分析: 权限问题")
        else:
            print(f"💡 错误分析: 其他问题 - {e}")
        
        return False

def test_script_syntax():
    """测试脚本语法"""
    print("\n🔍 测试脚本语法...")
    
    script_path = "xiaohongshu_auto_login_edge.py"
    
    if not os.path.exists(script_path):
        print(f"❌ 脚本文件不存在: {script_path}")
        return False
    
    try:
        with open(script_path, 'r', encoding='utf-8') as f:
            script_content = f.read()
        
        # 编译检查
        compile(script_content, script_path, 'exec')
        print("✅ 脚本语法正确")
        
        # 检查关键类和方法
        if "class XiaohongshuAutoLoginEdge" in script_content:
            print("✅ 找到主类 XiaohongshuAutoLoginEdge")
        
        if "def verify_edge_driver" in script_content:
            print("✅ 找到 Edge WebDriver 验证方法")
        
        if "def find_edge_executable" in script_content:
            print("✅ 找到 Edge 浏览器查找方法")
        
        if "msedgedriver.exe" in script_content:
            print("✅ 包含正确的 Edge WebDriver 文件名")
        
        return True
        
    except SyntaxError as e:
        print(f"❌ 脚本语法错误: {e}")
        return False
    except Exception as e:
        print(f"❌ 脚本检查失败: {e}")
        return False

def test_edge_webdriver_compatibility():
    """测试Edge WebDriver兼容性"""
    print("\n🔍 测试Edge WebDriver兼容性...")
    
    try:
        # 检查Edge浏览器版本
        edge_paths = [
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        ]
        
        edge_version = None
        for path in edge_paths:
            if os.path.exists(path):
                try:
                    import subprocess
                    result = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=10)
                    if result.returncode == 0:
                        version_output = result.stdout.strip()
                        # 提取版本号
                        import re
                        version_match = re.search(r'(\d+\.\d+\.\d+\.\d+)', version_output)
                        if version_match:
                            edge_version = version_match.group(1)
                            print(f"📋 Edge浏览器版本: {edge_version}")
                        break
                except:
                    continue
        
        # 检查WebDriver文件
        edge_driver_path = r"C:\Users\yangjh\Desktop\edgedriver_win64\msedgedriver.exe"
        if os.path.exists(edge_driver_path):
            try:
                import subprocess
                result = subprocess.run([edge_driver_path, "--version"], capture_output=True, text=True, timeout=10)
                if result.returncode == 0:
                    driver_version_output = result.stdout.strip()
                    print(f"📋 WebDriver版本信息: {driver_version_output}")
                    
                    # 简单的兼容性检查
                    if edge_version:
                        edge_major = edge_version.split('.')[0]
                        if edge_major in driver_version_output:
                            print("✅ WebDriver版本与Edge浏览器版本兼容")
                        else:
                            print("⚠️  WebDriver版本可能与Edge浏览器版本不匹配")
                            print(f"💡 Edge主版本: {edge_major}")
                            print("💡 建议下载匹配的WebDriver版本")
                    
                    return True
                else:
                    print("⚠️  无法获取WebDriver版本信息")
            except Exception as e:
                print(f"⚠️  检查WebDriver版本时出错: {e}")
        
        return False
        
    except Exception as e:
        print(f"❌ 兼容性测试失败: {e}")
        return False

def run_all_tests():
    """运行所有测试"""
    print("🧪 小红书Edge版本脚本测试工具")
    print("=" * 60)
    
    tests = [
        ("导入测试", test_imports),
        ("Edge WebDriver路径测试", test_edge_driver_path),
        ("Edge浏览器测试", test_edge_browser),
        ("Selenium Edge基本功能测试", test_selenium_edge_basic),
        ("脚本语法测试", test_script_syntax),
        ("Edge WebDriver兼容性测试", test_edge_webdriver_compatibility),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} 执行出错: {e}")
            results.append((test_name, False))
    
    # 汇总结果
    print("\n" + "=" * 60)
    print("📊 测试结果汇总:")
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"  {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n📈 总体结果: {passed}/{total} 项测试通过")
    
    if passed == total:
        print("🎉 所有测试通过！Edge版本脚本已准备就绪")
        print("\n🚀 下一步:")
        print("1. 运行 python xiaohongshu_auto_login_edge.py")
        print("2. 按照提示进行操作")
    else:
        print("⚠️  部分测试失败，请根据上述提示解决问题")
        
        if not results[0][1]:  # 导入测试失败
            print("\n💡 建议先运行: pip install -r requirements.txt")
        
        if not results[1][1]:  # WebDriver路径测试失败
            print("\n💡 建议下载Edge WebDriver并放置到指定路径")
        
        if not results[2][1]:  # Edge浏览器测试失败
            print("\n💡 建议安装Microsoft Edge浏览器")
    
    return passed == total

if __name__ == "__main__":
    success = run_all_tests()
    
    print("\n按回车键退出...")
    input()
    
    sys.exit(0 if success else 1)