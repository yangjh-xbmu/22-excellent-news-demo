# 小红书自动登录脚本 - Edge浏览器版

## 📋 项目概述

这是一个专为Microsoft Edge浏览器设计的小红书自动登录脚本，能够自动打开小红书网站、等待用户扫码登录，并在登录成功后尝试点击搜索框。

## 🌟 Edge版本特点

- ✨ **Edge浏览器支持**: 专门针对Microsoft Edge浏览器优化
- ✨ **指定WebDriver路径**: 使用固定路径配置，无需自动下载
- ✨ **智能浏览器检测**: 自动查找Edge浏览器安装路径
- ✨ **增强登录检测**: 多重策略检测登录状态
- ✨ **完善错误处理**: 详细的错误分析和解决方案
- ✨ **版本兼容性检查**: 自动检查WebDriver与浏览器版本匹配

## 📁 文件说明

| 文件名 | 说明 |
|--------|------|
| `xiaohongshu_auto_login_edge.py` | Edge版本主脚本 |
| `test_xiaohongshu_edge.py` | Edge版本测试工具 |
| `demo_xiaohongshu_edge.py` | Edge版本功能演示 |
| `requirements.txt` | 项目依赖包 |
| `README_Edge.md` | Edge版本说明文档 |

## 🔧 环境要求

### 系统要求
- Windows 10/11
- Python 3.7+
- Microsoft Edge浏览器

### 依赖包
- selenium >= 4.15.0
- webdriver-manager >= 4.0.0

## 📦 安装步骤

### 1. 安装Python依赖
```bash
pip install -r requirements.txt
```

### 2. 下载Edge WebDriver
1. 访问 [Microsoft Edge WebDriver下载页面](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/)
2. 下载与您的Edge浏览器版本匹配的WebDriver
3. 解压到指定路径: `C:\Users\yangjh\Desktop\edgedriver_win64\`
4. 确保文件名为: `msedgedriver.exe`

### 3. 验证安装
```bash
python test_xiaohongshu_edge.py
```

## 🚀 使用方法

### 基本使用
```bash
python xiaohongshu_auto_login_edge.py
```

### 功能演示
```bash
python demo_xiaohongshu_edge.py
```

### 测试验证
```bash
python test_xiaohongshu_edge.py
```

## 📱 使用流程

1. **启动脚本**: 运行 `python xiaohongshu_auto_login_edge.py`
2. **系统检查**: 脚本自动检查Python版本、依赖包、Edge浏览器和WebDriver
3. **浏览器启动**: 自动启动Edge浏览器并访问小红书网站
4. **扫码登录**: 使用小红书APP扫描页面上的二维码
5. **登录检测**: 脚本自动检测登录状态（最长等待5分钟）
6. **搜索框点击**: 登录成功后自动点击搜索框
7. **保持运行**: 浏览器保持打开，可继续使用小红书

## 🔍 WebDriver配置

### 路径配置
- **WebDriver路径**: `C:\Users\yangjh\Desktop\edgedriver_win64\msedgedriver.exe`
- **Edge浏览器路径**: 自动检测常见安装位置

### 版本匹配
脚本会自动检查Edge浏览器版本与WebDriver版本的兼容性：
- Edge浏览器版本: 通过 `msedge.exe --version` 获取
- WebDriver版本: 通过 `msedgedriver.exe --version` 获取
- 兼容性检查: 比较主版本号是否匹配

## 🛡️ 错误处理

### 常见问题及解决方案

#### 1. WebDriver文件不存在
**错误**: `❌ Edge WebDriver不存在`
**解决方案**:
- 下载对应版本的Edge WebDriver
- 确保文件路径正确: `C:\Users\yangjh\Desktop\edgedriver_win64\msedgedriver.exe`

#### 2. Edge浏览器未安装
**错误**: `❌ 未找到Edge浏览器`
**解决方案**:
- 从Microsoft官网下载并安装Edge浏览器
- 确保浏览器已正确安装

#### 3. 版本不兼容
**错误**: `⚠️ WebDriver版本可能与Edge浏览器版本不匹配`
**解决方案**:
- 检查Edge浏览器版本: 设置 → 关于Microsoft Edge
- 下载匹配的WebDriver版本

#### 4. 权限问题
**错误**: `⚠️ 文件可能缺少执行权限`
**解决方案**:
- 右键点击 `msedgedriver.exe` → 属性 → 安全
- 确保当前用户具有完全控制权限

#### 5. 网络连接问题
**错误**: 无法访问小红书网站
**解决方案**:
- 检查网络连接
- 确保可以正常访问 https://www.xiaohongshu.com
- 检查防火墙设置

## 📊 测试结果

运行 `python test_xiaohongshu_edge.py` 的预期结果：

```
📊 测试结果汇总:
  导入测试: ✅ 通过
  Edge WebDriver路径测试: ✅ 通过
  Edge浏览器测试: ✅ 通过
  Selenium Edge基本功能测试: ✅ 通过
  脚本语法测试: ✅ 通过
  Edge WebDriver兼容性测试: ✅ 通过

📈 总体结果: 6/6 项测试通过
🎉 所有测试通过！Edge版本脚本已准备就绪
```

## 🔄 版本对比

| 特性 | Chrome版本 | Edge版本 |
|------|------------|----------|
| 浏览器支持 | Chrome浏览器 | Microsoft Edge浏览器 |
| WebDriver管理 | 自动下载ChromeDriver | 指定路径配置EdgeDriver |
| 浏览器检测 | Chrome路径检测 | Edge路径检测 |
| 兼容性检查 | 基础版本检查 | 详细版本兼容性检查 |
| 错误处理 | 标准错误提示 | 增强错误分析和解决方案 |
| 用户体验 | 基础功能 | 优化的用户界面和提示 |

## ⚠️ 注意事项

1. **版本匹配**: 确保Edge WebDriver版本与浏览器版本匹配
2. **首次运行**: 首次运行可能需要较长时间加载
3. **网络稳定**: 保持网络连接稳定
4. **APP准备**: 准备好小红书APP进行扫码登录
5. **路径固定**: WebDriver路径已固定，请勿随意更改
6. **权限设置**: 确保WebDriver文件具有执行权限

## 🔧 技术实现

### 核心技术
- **Selenium WebDriver**: 浏览器自动化框架
- **Edge WebDriver**: Microsoft Edge浏览器驱动
- **Python**: 主要编程语言

### 关键功能
1. **Edge浏览器检测**: 智能查找Edge浏览器安装路径
2. **WebDriver验证**: 检查WebDriver文件存在性和权限
3. **版本兼容性**: 自动检查浏览器与WebDriver版本匹配
4. **登录状态检测**: 多重策略检测用户登录状态
5. **搜索框识别**: 使用多种选择器策略定位搜索框
6. **错误处理**: 完善的异常捕获和用户提示

### 浏览器配置
```python
# Edge选项配置
edge_options.add_argument('--no-sandbox')
edge_options.add_argument('--disable-dev-shm-usage')
edge_options.add_argument('--disable-blink-features=AutomationControlled')
edge_options.add_experimental_option("excludeSwitches", ["enable-automation"])
edge_options.add_experimental_option('useAutomationExtension', False)
```

## 📈 更新日志

### v1.0 (2024-09-03)
- ✨ 初始版本发布
- ✨ 支持Microsoft Edge浏览器
- ✨ 指定WebDriver路径配置
- ✨ 智能登录状态检测
- ✨ 多重搜索框识别策略
- ✨ 完善的错误处理机制
- ✨ 版本兼容性检查功能

## 📞 技术支持

如果遇到问题，请按以下步骤排查：

1. **运行测试**: `python test_xiaohongshu_edge.py`
2. **查看演示**: `python demo_xiaohongshu_edge.py`
3. **检查版本**: 确保Edge浏览器与WebDriver版本匹配
4. **验证路径**: 确认WebDriver文件路径正确
5. **检查权限**: 确保WebDriver文件具有执行权限

## 📄 许可证

本项目仅供学习和研究使用，请遵守相关网站的使用条款和法律法规。

---

**🎉 享受使用Edge版本的小红书自动登录脚本！**