---
name: su-browser-bot
description: Browser automation using DrissionPage (国产神器) - 控制浏览器自动化操作，无需API
tags: [browser, automation, drission, playwright, 浏览器自动化]
---

# Browser Automation Skill (DrissionPage)

使用国产神器 DrissionPage 进行浏览器自动化，支持接管已打开的 Chrome，反检测能力强。

## 安装

```bash
# 已安装在 venv-drission 环境中
source venv-drission/bin/activate
```

## 核心特性

| 特性 | DrissionPage | Playwright |
|------|-------------|------------|
| 接管已登录浏览器 | ✅ | ❌ |
| 反检测能力 | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| 中文支持 | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| 国内平台适配 | ⭐⭐⭐⭐⭐ | ⭐⭐ |

## 快速开始

### 1. 启动 Chrome 调试模式

```bash
# 在本地电脑上运行
google-chrome --remote-debugging-port=9222
```

### 2. 基础示例

```python
from DrissionPage import ChromiumPage

# 连接已打开的浏览器
page = ChromiumPage(9222)

# 打开网页
page.get('https://www.douyin.com')

# 查找元素并点击
page.ele('text:登录').click()

# 输入文本
page.ele('@placeholder=请输入账号').input('your_account')
```

## 常用操作

### 查找元素
```python
# 通过文本
page.ele('text:登录')

# 通过 CSS 选择器
page.ele('css:.login-btn')

# 通过 XPath
page.ele('xpath://button[@class="login"]')

# 通过属性
page.ele('@placeholder=请输入账号')
```

### 操作元素
```python
# 点击
ele.click()

# 输入文本
ele.input('text')

# 清空
ele.clear()

# 获取文本
print(ele.text)

# 获取属性
print(ele.attr('href'))
```

### 等待元素
```python
# 等待元素出现
ele = page.wait.ele_displayed('text:加载完成', timeout=10)

# 等待元素可点击
ele = page.wait.ele_clickable('text:提交', timeout=5)
```

### 执行 JavaScript
```python
# 执行 JS
result = page.run_js('return document.title')

# 滚动到页面底部
page.run_js('window.scrollTo(0, document.body.scrollHeight)')
```

## 实用脚本

见同目录下的示例脚本：
- `douyin_post.py` - 抖音自动发布
- `xiaohongshu_post.py` - 小红书自动发布
- `video_downloader.py` - 视频下载助手


---
## 🧬 SUSS-SSS 进化信息

- **原版**: browser-automation
- **进化版**: su-browser-bot
- **进化时间**: 2026-03-10 09:53
- **进化者**: SUSS v2.0 (Smart Unified Skill System)
