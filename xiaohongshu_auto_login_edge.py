#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书自动登录脚本 (Edge浏览器版)
功能：
1. 自动打开小红书网站
2. 等待用户扫码登录
3. 登录成功后点击搜索框
4. 使用Edge浏览器和指定的WebDriver路径
"""

import time
import sys
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class XiaohongshuAutoLoginEdge:
    def __init__(self):
        self.driver = None
        self.wait = None
        self.edge_driver_path = r"C:\Users\yangjh\Desktop\edgedriver_win64\msedgedriver.exe"
        
    def verify_edge_driver(self):
        """验证Edge WebDriver路径"""
        print("🔍 验证Edge WebDriver路径...")
        
        if os.path.exists(self.edge_driver_path):
            print(f"✅ 找到Edge WebDriver: {self.edge_driver_path}")
            return True
        else:
            print(f"❌ Edge WebDriver未找到: {self.edge_driver_path}")
            print("\n💡 请确保：")
            print("1. 已下载Edge WebDriver")
            print("2. 将msedgedriver.exe放置在指定路径")
            print("3. 路径为: C:\\Users\\yangjh\\Desktop\\edgedriver_win64\\msedgedriver.exe")
            return False
    
    def find_edge_executable(self):
        """查找Edge浏览器可执行文件"""
        possible_paths = [
            # Windows常见Edge路径
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Users\{}\AppData\Local\Microsoft\Edge\Application\msedge.exe".format(os.getenv('USERNAME', '')),
            # Edge Beta版本
            r"C:\Program Files (x86)\Microsoft\Edge Beta\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge Beta\Application\msedge.exe",
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                print(f"✅ 找到Edge浏览器: {path}")
                return path
        
        print("⚠️  未找到Edge浏览器，使用默认设置")
        return None
    
    def setup_driver(self):
        """设置Edge浏览器驱动"""
        try:
            print("🔧 正在设置Edge浏览器驱动...")
            
            # 验证WebDriver路径
            if not self.verify_edge_driver():
                return False
            
            # 查找Edge浏览器
            edge_path = self.find_edge_executable()
            
            # 设置Edge选项
            edge_options = Options()
            
            # 如果找到了Edge路径，设置它
            if edge_path:
                edge_options.binary_location = edge_path
            
            # 设置浏览器选项
            edge_options.add_argument('--no-sandbox')
            edge_options.add_argument('--disable-dev-shm-usage')
            edge_options.add_argument('--disable-blink-features=AutomationControlled')
            edge_options.add_argument('--disable-web-security')
            edge_options.add_argument('--allow-running-insecure-content')
            edge_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            edge_options.add_experimental_option('useAutomationExtension', False)
            
            # 设置用户代理
            edge_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0')
            
            # 创建Edge服务，使用指定的WebDriver路径
            service = Service(executable_path=self.edge_driver_path)
            
            # 初始化驱动
            self.driver = webdriver.Edge(service=service, options=edge_options)
            
            # 隐藏webdriver特征
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            # 设置窗口大小
            self.driver.maximize_window()
            
            # 设置等待时间
            self.wait = WebDriverWait(self.driver, 30)
            
            print("✅ Edge浏览器驱动设置成功")
            return True
            
        except Exception as e:
            print(f"❌ Edge浏览器驱动设置失败: {e}")
            
            # 提供详细的错误信息和解决方案
            print("\n🔧 Edge浏览器问题解决方案:")
            print("1. 确保已安装Microsoft Edge浏览器")
            print("2. 下载对应版本的Edge WebDriver")
            print("3. 将msedgedriver.exe放置在指定路径")
            print("4. 检查Edge浏览器版本与WebDriver版本是否匹配")
            
            return False
    
    def open_xiaohongshu(self):
        """打开小红书网站"""
        try:
            print("🌐 正在打开小红书网站...")
            self.driver.get("https://www.xiaohongshu.com")
            
            # 等待页面加载
            time.sleep(5)
            
            print("✅ 小红书网站已打开")
            print(f"📍 当前页面: {self.driver.current_url}")
            return True
            
        except Exception as e:
            print(f"❌ 打开小红书网站失败: {e}")
            return False
    
    def check_login_status(self):
        """检查登录状态"""
        try:
            # 检查多种登录成功的标志
            login_indicators = [
                # 搜索框
                "input[placeholder*='搜索']",
                "input[placeholder*='search']",
                ".search-input",
                # 用户头像
                ".avatar",
                ".user-avatar",
                "[class*='avatar']",
                # 导航栏用户相关元素
                ".nav-user",
                "[class*='user']",
                # 发布按钮
                "[class*='publish']",
                "[class*='post']",
                # 个人中心
                "[class*='profile']",
                "[href*='user']"
            ]
            
            for selector in login_indicators:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for element in elements:
                        if element.is_displayed():
                            return True
                except:
                    continue
            
            # 检查URL变化
            current_url = self.driver.current_url
            if "login" not in current_url.lower() and "signin" not in current_url.lower():
                # 进一步检查页面内容
                page_source = self.driver.page_source.lower()
                login_keywords = ['用户', 'user', '搜索', 'search', '发布', '个人中心', 'profile']
                if any(keyword in page_source for keyword in login_keywords):
                    return True
            
            return False
            
        except Exception as e:
            print(f"⚠️  检查登录状态时出错: {e}")
            return False
    
    def wait_for_login(self):
        """等待用户扫码登录"""
        try:
            print("📱 请使用小红书APP扫描二维码登录...")
            print("⏳ 等待登录完成（最长等待5分钟）...")
            print("💡 提示: 如果没有看到二维码，请刷新页面或点击登录按钮")
            
            max_wait_time = 300  # 5分钟
            start_time = time.time()
            check_interval = 3  # 每3秒检查一次
            
            while (time.time() - start_time) < max_wait_time:
                if self.check_login_status():
                    print("✅ 检测到登录成功！")
                    time.sleep(3)  # 等待页面完全加载
                    return True
                
                elapsed_time = int(time.time() - start_time)
                remaining_time = max_wait_time - elapsed_time
                
                if elapsed_time % 30 == 0:  # 每30秒显示一次提示
                    print(f"⏳ 等待登录中... (剩余时间: {remaining_time}秒)")
                    print(f"📍 当前页面: {self.driver.current_url}")
                
                time.sleep(check_interval)
            
            print("⏰ 登录等待超时，请重新运行脚本")
            return False
            
        except Exception as e:
            print(f"❌ 等待登录过程中出错: {e}")
            return False
    
    def find_search_box(self):
        """寻找搜索框"""
        search_selectors = [
            # 常见的搜索框选择器
            "input[placeholder*='搜索']",
            "input[placeholder*='search']",
            "input[placeholder*='Search']",
            ".search-input",
            "[data-testid*='search']",
            "input[type='search']",
            ".search-box input",
            "#search-input",
            ".header-search input",
            "input[class*='search']",
            "[class*='search'] input",
            ".search input",
            "input[name*='search']",
            "input[id*='search']",
            # 更通用的选择器
            "input[placeholder]",
            ".input",
            "input[type='text']"
        ]
        
        for selector in search_selectors:
            try:
                elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                for element in elements:
                    if element.is_displayed() and element.is_enabled():
                        # 检查是否可能是搜索框
                        placeholder = element.get_attribute("placeholder") or ""
                        class_name = element.get_attribute("class") or ""
                        if any(keyword in (placeholder + class_name).lower() for keyword in ['search', '搜索', 'find', '查找']):
                            return element
                        # 如果没有明确的搜索关键词，但是是可见的输入框，也可能是搜索框
                        if not placeholder and element.is_displayed():
                            return element
            except:
                continue
        
        return None
    
    def click_search_box(self):
        """点击搜索框"""
        try:
            print("🔍 正在寻找搜索框...")
            
            search_box = self.find_search_box()
            
            if search_box:
                # 获取搜索框信息
                placeholder = search_box.get_attribute("placeholder") or "无占位符"
                class_name = search_box.get_attribute("class") or "无类名"
                print(f"🎯 找到搜索框 - 占位符: {placeholder}, 类名: {class_name}")
                
                # 滚动到搜索框位置
                self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", search_box)
                time.sleep(1)
                
                # 高亮显示搜索框（用于确认）
                self.driver.execute_script("arguments[0].style.border='3px solid red';", search_box)
                time.sleep(1)
                
                # 点击搜索框
                search_box.click()
                print("✅ 成功点击搜索框")
                
                # 移除高亮
                self.driver.execute_script("arguments[0].style.border='';", search_box)
                
                # 验证搜索框是否获得焦点
                time.sleep(1)
                active_element = self.driver.switch_to.active_element
                if active_element == search_box:
                    print("✅ 搜索框已获得焦点，可以开始输入")
                else:
                    print("⚠️  搜索框可能未获得焦点")
                
                return True
            else:
                print("❌ 未找到搜索框")
                print("🔍 页面分析:")
                
                # 分析页面中的输入框
                all_inputs = self.driver.find_elements(By.TAG_NAME, "input")
                print(f"📝 页面中共找到 {len(all_inputs)} 个输入框")
                
                for i, input_elem in enumerate(all_inputs[:10]):  # 显示前10个
                    try:
                        placeholder = input_elem.get_attribute("placeholder") or "无"
                        class_name = input_elem.get_attribute("class") or "无"
                        input_type = input_elem.get_attribute("type") or "text"
                        visible = input_elem.is_displayed()
                        enabled = input_elem.is_enabled()
                        print(f"  {i+1}. 类型:{input_type}, 占位符:{placeholder[:20]}, 可见:{visible}, 可用:{enabled}")
                    except:
                        print(f"  {i+1}. 无法获取信息")
                
                return False
                
        except Exception as e:
            print(f"❌ 点击搜索框失败: {e}")
            return False
    
    def run(self):
        """运行主流程"""
        try:
            print("🚀 开始执行小红书自动登录脚本 (Edge浏览器版)")
            print("=" * 60)
            
            # 1. 设置浏览器驱动
            if not self.setup_driver():
                return False
            
            # 2. 打开小红书网站
            if not self.open_xiaohongshu():
                return False
            
            # 3. 等待用户登录
            if not self.wait_for_login():
                return False
            
            # 4. 点击搜索框
            if not self.click_search_box():
                print("⚠️  虽然未能自动点击搜索框，但登录已成功")
                print("💡 您可以手动点击搜索框继续使用")
            
            print("=" * 60)
            print("🎉 脚本执行完成！")
            print("💡 Edge浏览器将保持打开状态，您可以继续使用小红书")
            print("📝 如需关闭浏览器，请按回车键")
            
            # 保持浏览器打开
            input("\n按回车键关闭浏览器...")
            
            return True
            
        except KeyboardInterrupt:
            print("\n⚠️  用户中断了脚本执行")
            return False
        except Exception as e:
            print(f"❌ 脚本执行过程中出错: {e}")
            import traceback
            traceback.print_exc()
            return False
        finally:
            self.cleanup()
    
    def cleanup(self):
        """清理资源"""
        if self.driver:
            try:
                self.driver.quit()
                print("🧹 Edge浏览器已关闭")
            except:
                pass

def check_system_requirements():
    """检查系统要求"""
    print("🔍 检查系统要求...")
    
    # 检查Python版本
    python_version = sys.version_info
    if python_version.major >= 3 and python_version.minor >= 7:
        print(f"✅ Python版本: {python_version.major}.{python_version.minor}.{python_version.micro}")
    else:
        print(f"❌ Python版本过低: {python_version.major}.{python_version.minor}.{python_version.micro}")
        print("需要Python 3.7或更高版本")
        return False
    
    # 检查依赖
    try:
        import selenium
        print("✅ Selenium已安装")
    except ImportError as e:
        print(f"❌ 缺少依赖: {e}")
        print("请运行: pip install selenium")
        return False
    
    return True

def main():
    """主函数"""
    print("小红书自动登录脚本 (Edge浏览器版) v1.0")
    print("作者：AI助手")
    print("\n🌟 Edge版本特点:")
    print("✨ 使用Microsoft Edge浏览器")
    print("✨ 指定WebDriver路径配置")
    print("✨ 智能登录状态检测")
    print("✨ 多重搜索框识别策略")
    
    # 检查系统要求
    if not check_system_requirements():
        input("\n按回车键退出...")
        sys.exit(1)
    
    print("\n⚠️  使用说明:")
    print("1. 脚本将自动打开Edge浏览器")
    print("2. 访问小红书网站")
    print("3. 请使用小红书APP扫描二维码登录")
    print("4. 登录成功后会自动点击搜索框")
    print("5. 浏览器保持打开，可继续使用")
    
    print("\n📋 WebDriver配置:")
    print("路径: C:\\Users\\yangjh\\Desktop\\edgedriver_win64\\msedgedriver.exe")
    
    print("\n按回车键开始...")
    input()
    
    # 创建并运行自动登录实例
    auto_login = XiaohongshuAutoLoginEdge()
    success = auto_login.run()
    
    if success:
        print("\n✅ 脚本执行成功！")
    else:
        print("\n❌ 脚本执行失败")
        print("\n🔧 常见问题解决方案:")
        print("1. 确保Edge浏览器已正确安装")
        print("2. 下载对应版本的Edge WebDriver")
        print("3. 将msedgedriver.exe放置在指定路径")
        print("4. 检查网络连接")
        print("5. 确保Edge浏览器版本与WebDriver版本匹配")
        input("\n按回车键退出...")
        sys.exit(1)

if __name__ == "__main__":
    main()