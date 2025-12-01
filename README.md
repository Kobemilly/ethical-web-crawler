# 🕷️ Ethical Web Crawler

符合國際規範的道德爬蟲系統 - 三合一解決方案

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![UV](https://img.shields.io/badge/UV-Package%20Manager-purple.svg)](https://github.com/astral-sh/uv)
[![Version](https://img.shields.io/badge/Version-0.3.0-brightgreen.svg)](https://github.com/)

## 📋 系統概覽

本系統提供三大核心功能模組：

```
🕷️ 道德爬蟲引擎 ──┐
                  ├──► 完整的負責任爬蟲解決方案
📋 合規性檢查器 ──┤
                  │
🔍 程式碼分析器 ──┘
```

## 🌟 特色功能

### 核心模組
- **🕷️ 道德爬蟲引擎**: 遵循 robots.txt 的智能爬蟲
- **📋 合規性檢查器**: 評估爬蟲配置的合規性 (0-100分)
- **🔍 程式碼分析器**: 分析第三方爬蟲程式碼的安全性

### 技術特性
- **🤖 robots.txt 合規**: 自動檢查並遵守網站的 robots.txt 規範 (RFC 9309)
- **⏱️ 智慧延遲**: 實施延遲策略，避免對目標網站造成負載
- **🔄 User-Agent 輪換**: 支援多種 User-Agent 輪換策略
- **⚡ 異步併發**: 支援異步併發請求處理
- **🛡️ 安全優先**: 內建異常處理和重試機制
- **📝 詳細日誌**: 完整的爬取過程日誌記錄
- **🌳 AST 解析**: 深度程式碼分析和配置提取

## 🚀 快速開始

### 安裝依賴

```bash
# 確保已安裝 uv 包管理器
# 安裝專案依賴
uv sync
```

### 基本使用

```python
from ethical_web_crawler import crawl_url, crawl_urls
import asyncio

# 爬取單個 URL
result = crawl_url("https://example.com", respect_robots=True)
if result:
    print(f"標題: {result['title']}")
    print(f"狀態碼: {result['status_code']}")

# 異步爬取多個 URL
urls = ["https://example1.com", "https://example2.com"]
results = asyncio.run(crawl_urls(urls))
```

### 合規性檢查

```python
from ethical_web_crawler import check_crawler_compliance

# 爬蟲配置
config = {
    'delay_range': (2, 5),
    'max_concurrent': 3,
    'respect_robots_txt': True,
    'session_timeout': 30,
    'user_agent': 'EthicalBot/1.0 (+https://example.com/bot; contact@example.com)'
}

# 目標 URL 列表
urls = ['https://example.com', 'https://httpbin.org/html']

# 執行合規性檢查
report = check_crawler_compliance(config, urls)
print(f"合規性評分: {report.overall_score}/100")
print(f"合規等級: {report.compliance_level}")
```

### 程式碼分析

```python
from ethical_web_crawler import analyze_crawler_code

# 分析第三方爬蟲程式碼
result = analyze_crawler_code(
    file_path="sample_crawler.py",
    save_report=True  # 自動儲存分析報告
)

# 檢視分析結果
print(f"檔案: {result.file_path}")
print(f"提取的配置: {result.extracted_config}")
print(f"檢測到的問題: {result.code_issues}")

# 如果有合規性評分
if result.compliance_report:
    print(f"合規性分數: {result.compliance_report.overall_score}/100")
    print(f"合規等級: {result.compliance_report.compliance_level}")
```

## 🔍 合規性檢查功能

### 自動檢查項目

#### 🛠️ 技術合規性 (40%)
- **延遲設定**: 檢查請求間延遲時間是否合理
- **併發限制**: 檢查同時請求數是否過多
- **User-Agent**: 檢查是否有明確的身份識別
- **超時設定**: 檢查請求超時時間配置
- **robots.txt**: 檢查是否遵守 robots.txt 規範

#### ⚖️ 法律合規性 (30%)
- **使用條款**: 檢查目標網站使用條款
- **版權聲明**: 檢查版權保護內容
- **隱私政策**: 檢查隱私政策要求

#### 🤝 道德合規性 (30%)
- **爬取目的**: 檢查是否明確說明用途
- **服務器尊重**: 檢查對服務器資源的尊重程度
- **透明度**: 檢查是否提供聯繫資訊
- **資料使用**: 檢查資料使用合理性

### 合規等級

- **🟢 優秀 (90-100分)**: 符合所有主要規範
- **🔵 良好 (75-89分)**: 基本合規，少量改善空間
- **🟡 可接受 (60-74分)**: 合規但需要改善
- **🟠 需要改善 (40-59分)**: 存在多個問題
- **🔴 嚴重問題 (0-39分)**: 存在嚴重合規問題

## 📚 使用範例

### 基本範例
```bash
# 執行基本爬蟲範例
uv run examples/simple_crawl_example.py
```

### 新聞爬蟲範例
```bash
# 執行新聞爬蟲範例
uv run examples/news_crawler_example.py
```

### 合規性檢查範例
```bash
# 執行合規性檢查範例
uv run examples/compliance_check_example.py
```

### 程式碼分析範例
```bash
# 執行程式碼分析範例
uv run examples/code_analysis_example.py
```

## 🛠️ API 文檔

### EthicalCrawler 類

#### 主要方法

##### `crawl_single_url(url, **kwargs)`
爬取單個 URL

##### `crawl_multiple_urls(urls, **kwargs)`
異步爬取多個 URL

##### `can_crawl(url, user_agent='*')`
檢查是否可以爬取指定 URL

### CrawlerComplianceChecker 類

#### 主要方法

##### `check_robots_compliance(config, urls)`
檢查 robots.txt 合規性

##### `check_technical_compliance(config)`
檢查技術合規性

##### `check_legal_compliance(urls)`
檢查法律合規性

##### `check_ethical_compliance(config, urls)`
檢查道德合規性

##### `generate_compliance_report(config, urls)`
生成完整合規性報告

### CrawlerCodeAnalyzer 類

#### 主要方法

##### `analyze_python_file(file_path)`
分析 Python 爬蟲檔案

##### `generate_analysis_report(result)`
生成分析報告

##### `save_analysis_report(result, output_file=None)`
儲存分析報告

### 便捷函數

#### `check_crawler_compliance(config, urls, save_report=True)`
便捷的合規性檢查函數

#### `analyze_crawler_code(file_path, save_report=True)`
便捷的程式碼分析函數

## ⚠️ 重要注意事項

### 法律和道德考量

1. **遵守 robots.txt**: 始終檢查並遵守目標網站的 robots.txt
2. **尊重服務條款**: 閱讀並遵守網站的使用條款
3. **適度延遲**: 設定合理的請求延遲，避免對網站造成負載
4. **版權尊重**: 尊重內容的版權和知識產權
5. **優先使用 API**: 如果網站提供 API，優先使用官方 API

### 最佳實踐

```python
# ✅ 良好實踐
crawler_config = {
    'delay_range': (2, 5),      # 較長延遲
    'max_concurrent': 2,        # 較少併發
    'respect_robots_txt': True, # 遵守 robots.txt
    'user_agent': 'EthicalBot/1.0 (+https://example.com/bot; contact@example.com)'
}

# ❌ 不建議的做法
bad_config = {
    'delay_range': (0, 0.1),    # 過短延遲
    'max_concurrent': 50,       # 過多併發
    'respect_robots_txt': False # 忽略 robots.txt
}
```

## 🎯 合規性檢查範例結果

### 優秀配置範例
```
🔍 爬蟲合規性檢查報告
總體評分: 85/100
合規等級: 良好
技術合規: 95/100
法律合規: 70/100
道德合規: 90/100

💡 改善建議:
1. 檢查目標網站使用條款
2. 確認資料使用符合法律要求
```

### 問題配置範例
```
🔍 爬蟲合規性檢查報告
總體評分: 23/100
合規等級: 嚴重問題
技術合規: 20/100
法律合規: 10/100
道德合規: 40/100

⚠️ 發現問題:
1. [CRITICAL] 未啟用 robots.txt 檢查
2. [HIGH] 延遲時間過短
3. [HIGH] 併發數過高

💡 改善建議:
1. 立即啟用 robots.txt 檢查
2. 增加延遲時間到 1-3 秒
3. 減少併發數到 5 以下
```

## 📄 授權條款

本專案採用 MIT 授權條款。

## 📚 詳細文檔

- **[完整使用指南](USAGE.md)** - 詳細的使用說明和 API 文檔
- **[系統架構文檔](ARCHITECTURE.md)** - 技術架構和設計理念
- **[範例程式碼](examples/)** - 實際使用範例和最佳實踐

## 🛠️ 開發資訊

### 專案結構
```
ethical-web-crawler/
├── src/ethical_web_crawler/    # 核心模組
│   ├── ethical_crawler.py      # 爬蟲引擎
│   ├── compliance_checker.py   # 合規檢查器
│   └── code_analyzer.py        # 程式碼分析器
├── examples/                   # 使用範例
├── USAGE.md                   # 詳細使用指南
└── ARCHITECTURE.md            # 系統架構文檔
```

### 技術棧
- **Python 3.10+** (uv 管理)
- **aiohttp** - 非同步 HTTP 客戶端
- **BeautifulSoup4** - HTML 解析
- **AST** - 程式碼語法分析
- **robots.txt** - RFC 9309 支援

## 🙋‍♂️ 支援

如有問題或建議，請：

1. 查看 [完整使用指南](USAGE.md)
2. 查看 [範例代碼](examples/)
3. 閱讀 [架構文檔](ARCHITECTURE.md)
4. 提交 Issue 或 Pull Request

## 🔗 相關資源

- [RFC 9309 - robots.txt](https://tools.ietf.org/rfc/rfc9309.txt)
- [GDPR 合規指南](https://gdpr.eu/)
- [Python AST 模組文檔](https://docs.python.org/3/library/ast.html)
- [aiohttp 文檔](https://docs.aiohttp.org/)

---

**⚡ 記住：爬蟲的力量帶來了責任。請始終以道德和合法的方式使用這個工具！**

**🔍 使用合規性檢查器確保您的爬蟲符合所有國際規範和最佳實踐。**

**📊 利用程式碼分析器評估第三方爬蟲程式碼的安全性和合規性。**

---

**最後更新**: 2025-11-28 | **版本**: v0.3.0 | **作者**: Claude Code