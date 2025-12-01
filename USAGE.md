# 🕷️ 道德爬蟲系統 (Ethical Web Crawler) - 完整使用指南

## 📋 專案概覽

道德爬蟲系統是一套符合國際規範的網路爬蟲解決方案，專為負責任的資料收集設計。系統提供三大核心功能：
- **道德爬蟲引擎** - 遵循 robots.txt 的智能爬蟲
- **合規性檢查器** - 評估爬蟲配置的合規性
- **程式碼分析器** - 分析第三方爬蟲程式碼

## 🏗️ 技術棧架構

### 核心技術組件
```
Python 3.10+ (uv 管理)
├── Web Crawling Engine
│   ├── aiohttp (3.13.2+)     - 非同步 HTTP 客戶端
│   ├── requests (2.32.5+)    - 同步 HTTP 客戶端
│   └── fake-useragent (2.2.0+) - User-Agent 輪換
├── HTML Processing
│   ├── beautifulsoup4 (4.14.2+) - HTML 解析
│   └── lxml (6.0.2+)          - XML/HTML 解析器
├── Code Analysis
│   ├── ast (內建)            - 抽象語法樹解析
│   ├── re (內建)             - 正則表達式
│   └── importlib (內建)      - 動態模組載入
└── Compliance Framework
    ├── urllib.robotparser     - robots.txt 解析
    ├── dataclasses           - 資料結構定義
    └── logging               - 日誌記錄
```

### 系統架構圖

```mermaid
graph TB
    subgraph "Input Layer"
        A[URL List] --> B[Crawler Config]
        C[Third-party Code] --> D[Analysis Request]
    end

    subgraph "Core Engine"
        E[EthicalCrawler] --> F[robots.txt Checker]
        E --> G[Rate Limiter]
        E --> H[User-Agent Manager]

        I[ComplianceChecker] --> J[Technical Score]
        I --> K[Legal Score]
        I --> L[Ethical Score]

        M[CodeAnalyzer] --> N[AST Parser]
        M --> O[Regex Extractor]
        M --> P[Issue Detector]
    end

    subgraph "Processing Flow"
        F --> Q[URL Validation]
        G --> R[Delay Management]
        H --> S[Request Execution]

        J --> T[Compliance Report]
        K --> T
        L --> T

        N --> U[Config Extraction]
        O --> U
        P --> V[Code Issues]
    end

    subgraph "Output Layer"
        Q --> W[Crawled Data]
        R --> W
        S --> W

        T --> X[Compliance Score]
        U --> Y[Analysis Report]
        V --> Y
    end

    style E fill:#e1f5fe
    style I fill:#f3e5f5
    style M fill:#e8f5e8
```

## 🚀 快速開始

### 系統需求
- Python 3.10+
- UV 套件管理器
- Linux/macOS/Windows

### 安裝步驟

1. **環境設置**
```bash
# 克隆專案
git clone <repository-url>
cd ethical-web-crawler

# 安裝依賴
uv sync

# 驗證安裝
uv run python -c "from ethical_web_crawler import EthicalCrawler; print('Installation successful')"
```

2. **基本使用**
```bash
# 運行基本爬蟲範例
uv run examples/simple_crawl_example.py

# 運行合規性檢查範例
uv run examples/compliance_check_example.py

# 運行程式碼分析範例
uv run examples/code_analysis_example.py
```

## 📚 功能模組詳細說明

### 1. 道德爬蟲引擎 (EthicalCrawler)

#### 核心特性
- ✅ 自動遵守 robots.txt 規範 (RFC 9309)
- ✅ 智慧延遲策略 (1-3秒可調)
- ✅ User-Agent 輪換避免封鎖
- ✅ 併發請求控制 (預設最多5個)
- ✅ 異常處理與重試機制
- ✅ 全面日誌記錄

#### API 使用範例

```python
from ethical_web_crawler import EthicalCrawler

# 基本配置
crawler = EthicalCrawler(
    delay_range=(2, 4),      # 延遲 2-4 秒
    max_concurrent=3,        # 最多 3 個併發
    respect_robots_txt=True  # 遵守 robots.txt
)

# 爬取單一 URL
result = crawler.crawl_url("https://httpbin.org/html")
print(f"Status: {result.status_code}")
print(f"Content: {result.content[:200]}")

# 批次爬取多個 URL
urls = [
    "https://httpbin.org/html",
    "https://httpbin.org/json",
    "https://httpbin.org/user-agent"
]

results = crawler.crawl_urls(urls)
for url, result in zip(urls, results):
    if result.success:
        print(f"✅ {url}: {result.status_code}")
    else:
        print(f"❌ {url}: {result.error}")
```

#### 進階配置
```python
from fake_useragent import UserAgent

# 自訂 User-Agent 列表
ua = UserAgent()
custom_agents = [
    "MyBot/1.0 (+https://example.com/bot)",
    "EthicalCrawler/1.0 (Research Purpose)",
    ua.random  # 隨機瀏覽器 Agent
]

crawler = EthicalCrawler(
    delay_range=(3, 6),           # 較長延遲
    max_concurrent=2,             # 較少併發
    user_agent_list=custom_agents,# 自訂 User-Agent
    session_timeout=30,           # 30秒超時
    respect_robots_txt=True
)
```

### 2. 合規性檢查器 (CrawlerComplianceChecker)

#### 評分機制
合規性評分採用加權平均：
- **技術合規 (40%)**: 延遲時間、併發數、超時設定
- **法律合規 (30%)**: robots.txt 遵守、User-Agent 識別
- **道德合規 (30%)**: 爬取頻率、目標網站類型

#### 評分標準
```
90-100 分: EXCELLENT (優秀) - 完全合規
70-89 分:  GOOD (良好) - 輕微問題
50-69 分:  FAIR (尚可) - 需要改善
30-49 分:  POOR (不佳) - 嚴重問題
0-29 分:   CRITICAL (危險) - 極度不當
```

#### API 使用範例
```python
from ethical_web_crawler import CrawlerComplianceChecker

# 創建檢查器
checker = CrawlerComplianceChecker()

# 定義爬蟲配置
crawler_config = {
    'delay_range': (2, 4),
    'max_concurrent': 3,
    'respect_robots_txt': True,
    'user_agent': 'EthicalBot/1.0 (+https://example.com; contact@example.com)',
    'session_timeout': 30
}

# 目標 URL
target_urls = [
    'https://httpbin.org/html',
    'https://httpbin.org/json'
]

# 生成合規性報告
report = checker.generate_compliance_report(crawler_config, target_urls)

print(f"總分: {report.overall_score}/100")
print(f"等級: {report.compliance_level}")
print(f"技術合規: {report.technical_compliance['score']}/100")
print(f"法律合規: {report.legal_compliance['score']}/100")
print(f"道德合規: {report.ethical_compliance['score']}/100")

# 顯示問題清單
for issue in report.issues:
    print(f"⚠️ {issue.severity}: {issue.title}")
    print(f"   {issue.description}")
```

#### 便捷函數使用
```python
from ethical_web_crawler import check_crawler_compliance

# 直接使用便捷函數
score = check_crawler_compliance(crawler_config, target_urls)
print(f"快速評分: {score}/100")
```

### 3. 程式碼分析器 (CrawlerCodeAnalyzer)

#### 分析能力
- 🔍 **AST 解析**: 深度分析 Python 語法樹
- 🔍 **配置提取**: 自動識別延遲、併發、User-Agent等設定
- 🔍 **URL 檢測**: 提取程式碼中的目標 URL
- 🔍 **問題識別**: 發現常見的不良實踐
- 🔍 **合規性評估**: 整合合規性檢查

#### API 使用範例
```python
from ethical_web_crawler import CrawlerCodeAnalyzer, analyze_crawler_code

# 方法1: 使用便捷函數 (推薦)
result = analyze_crawler_code(
    file_path="sample_crawlers/bad_crawler.py",
    save_report=True  # 自動儲存報告
)

# 方法2: 使用分析器類別
analyzer = CrawlerCodeAnalyzer()
result = analyzer.analyze_python_file("sample_crawlers/good_crawler.py")

# 檢視分析結果
print(f"檔案: {result.file_path}")
print(f"提取的配置: {result.extracted_config}")
print(f"檢測到的 URL: {result.detected_urls}")
print(f"使用的函式庫: {result.libraries_used}")
print(f"發現的問題: {result.code_issues}")

# 如果有合規性報告
if result.compliance_report:
    print(f"合規性分數: {result.compliance_report.overall_score}/100")

# 生成詳細報告
report = analyzer.generate_analysis_report(result)
print(report)
```

#### 程式碼問題檢測範例
分析器能檢測以下常見問題：

```python
# ❌ 不良實踐範例
delay = 0                    # 無延遲 -> 檢測到問題
max_threads = 50            # 過多併發 -> 檢測到問題
user_agent = "Mozilla/5.0..." # 模擬瀏覽器 -> 檢測到問題
while True:                 # 無限迴圈 -> 檢測到問題
    pass

# ✅ 良好實踐範例
delay_min, delay_max = 2, 4           # 適當延遲
max_workers = 2                       # 合理併發
user_agent = "EthicalBot/1.0 (+url)"  # 明確識別
check_robots_txt(url)                 # 遵守 robots.txt
```

## 📊 實際使用案例

### 案例1: 新聞網站爬蟲
```python
# news_crawler.py
from ethical_web_crawler import EthicalCrawler
import logging

# 設定日誌
logging.basicConfig(level=logging.INFO)

# 創建專門的新聞爬蟲
news_crawler = EthicalCrawler(
    delay_range=(3, 5),        # 較長延遲保護網站
    max_concurrent=2,          # 低併發避免過載
    user_agent_list=[
        "NewsBot/1.0 (+https://company.com/crawler-policy; news@company.com)"
    ],
    respect_robots_txt=True
)

# 新聞網站 URL
news_urls = [
    "https://httpbin.org/html",  # 測試用
    # 實際使用時替換為真實新聞 URL
]

# 執行爬取
results = news_crawler.crawl_urls(news_urls)

# 處理結果
for i, result in enumerate(results):
    if result.success:
        print(f"✅ 爬取成功: {news_urls[i]}")
        # 這裡可以進行內容解析
        # soup = BeautifulSoup(result.content, 'html.parser')
        # title = soup.find('title').text
    else:
        print(f"❌ 爬取失敗: {news_urls[i]} - {result.error}")
```

### 案例2: 第三方程式碼審查
```python
# code_review.py
from ethical_web_crawler import analyze_crawler_code

def review_crawler_code(file_path):
    """審查第三方提供的爬蟲程式碼"""

    print(f"🔍 開始分析: {file_path}")

    # 執行完整分析
    result = analyze_crawler_code(file_path, save_report=True)

    # 評估結果
    if result.compliance_report:
        score = result.compliance_report.overall_score
        level = result.compliance_report.compliance_level

        print(f"\n📊 分析結果:")
        print(f"合規性分數: {score}/100 ({level})")

        if score >= 70:
            print("✅ 程式碼品質良好，可以使用")
        elif score >= 50:
            print("⚠️ 程式碼需要改善，建議修正後使用")
        else:
            print("❌ 程式碼存在嚴重問題，不建議使用")

        # 列出主要問題
        if result.compliance_report.issues:
            print("\n🚨 需要關注的問題:")
            for issue in result.compliance_report.issues[:3]:
                print(f"  • {issue.title}")

    return result

# 使用範例
if __name__ == "__main__":
    # 審查範例程式碼
    review_crawler_code("examples/sample_crawlers/bad_crawler.py")
    review_crawler_code("examples/sample_crawlers/good_crawler.py")
```

### 案例3: 批次合規性檢查
```python
# batch_compliance.py
from ethical_web_crawler import CrawlerComplianceChecker

def batch_compliance_check():
    """批次檢查多種爬蟲配置"""

    checker = CrawlerComplianceChecker()

    # 定義多種配置
    configs = {
        "aggressive": {
            'delay_range': (0.1, 0.5),
            'max_concurrent': 20,
            'respect_robots_txt': False,
            'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        },
        "moderate": {
            'delay_range': (1, 2),
            'max_concurrent': 5,
            'respect_robots_txt': True,
            'user_agent': 'DataBot/1.0 (+https://example.com)'
        },
        "conservative": {
            'delay_range': (3, 5),
            'max_concurrent': 2,
            'respect_robots_txt': True,
            'user_agent': 'ResearchBot/1.0 (+https://university.edu/bot; research@university.edu)'
        }
    }

    target_urls = ['https://httpbin.org/html']

    # 批次檢查
    results = {}
    for name, config in configs.items():
        report = checker.generate_compliance_report(config, target_urls)
        results[name] = report.overall_score

        print(f"{name:12} 配置: {report.overall_score:3d}/100 ({report.compliance_level})")

    # 推薦配置
    best_config = max(results, key=results.get)
    print(f"\n🏆 推薦使用: {best_config} 配置 (分數: {results[best_config]}/100)")

    return results

if __name__ == "__main__":
    batch_compliance_check()
```

## 🔧 命令列工具

### 直接執行範例
```bash
# 基本爬蟲示範
uv run examples/simple_crawl_example.py

# 合規性檢查示範
uv run examples/compliance_check_example.py

# 程式碼分析示範
uv run examples/code_analysis_example.py

# 新聞爬蟲示範
uv run examples/news_crawler_example.py
```

### 自訂參數執行
```bash
# 使用環境變數控制行為
export CRAWLER_DELAY_MIN=2
export CRAWLER_DELAY_MAX=5
export CRAWLER_MAX_CONCURRENT=3
uv run examples/simple_crawl_example.py

# 或直接在程式碼中修改參數
```

## 📁 專案結構說明

```
ethical-web-crawler/
├── src/
│   └── ethical_web_crawler/
│       ├── __init__.py           # 模組入口點
│       ├── ethical_crawler.py    # 核心爬蟲引擎
│       ├── compliance_checker.py # 合規性檢查器
│       └── code_analyzer.py      # 程式碼分析器
├── examples/
│   ├── simple_crawl_example.py   # 基本爬蟲範例
│   ├── compliance_check_example.py # 合規檢查範例
│   ├── code_analysis_example.py  # 程式碼分析範例
│   ├── news_crawler_example.py   # 新聞爬蟲範例
│   └── sample_crawlers/
│       ├── bad_crawler.py        # 不良實踐範例
│       └── good_crawler.py       # 良好實踐範例
├── pyproject.toml                # 專案配置檔
├── uv.lock                      # 依賴鎖定檔
└── README.md                    # 專案說明
```

## ⚙️ 配置參數詳解

### EthicalCrawler 參數
| 參數 | 類型 | 預設值 | 說明 |
|------|------|--------|------|
| `delay_range` | tuple | `(1, 3)` | 請求間延遲範圍(秒) |
| `max_concurrent` | int | `5` | 最大併發請求數 |
| `user_agent_list` | List[str] | `None` | 自訂 User-Agent 列表 |
| `respect_robots_txt` | bool | `True` | 是否遵守 robots.txt |
| `session_timeout` | int | `30` | 請求超時時間(秒) |

### 合規性評分權重
| 類別 | 權重 | 評分項目 |
|------|------|----------|
| 技術合規 | 40% | 延遲時間、併發數、超時設定 |
| 法律合規 | 30% | robots.txt、User-Agent 識別 |
| 道德合規 | 30% | 爬取頻率、網站類型、目的合理性 |

## 🚨 常見問題與解決方案

### Q1: 爬蟲被網站封鎖怎麼辦？
```python
# 解決方案：增加延遲和改善 User-Agent
crawler = EthicalCrawler(
    delay_range=(5, 10),          # 增加延遲時間
    max_concurrent=1,             # 降低併發數
    user_agent_list=[
        "ResearchBot/1.0 (+https://your-site.com; contact@your-site.com)"
    ],
    respect_robots_txt=True       # 確保遵守規範
)
```

### Q2: robots.txt 檢查失敗
```python
# 解決方案：添加錯誤處理
try:
    result = crawler.crawl_url(url)
except Exception as e:
    if "robots.txt" in str(e):
        print(f"robots.txt 禁止爬取: {url}")
    else:
        print(f"其他錯誤: {e}")
```

### Q3: 程式碼分析器無法識別配置
```python
# 確保配置使用標準命名
delay_min = 2          # ✅ 可識別
delay_max = 4          # ✅ 可識別
sleep_time = 3         # ✅ 可識別

my_custom_delay = 2    # ❌ 可能無法識別
```

### Q4: 記憶體使用過多
```python
# 解決方案：控制批次大小
def crawl_large_list(urls, batch_size=10):
    for i in range(0, len(urls), batch_size):
        batch = urls[i:i+batch_size]
        results = crawler.crawl_urls(batch)
        # 處理結果並清理記憶體
        yield from results
```

## 📈 效能優化建議

### 1. 合理設定併發數
```python
# 根據目標網站調整
crawler = EthicalCrawler(
    max_concurrent=2,     # 小網站用 1-2
    # max_concurrent=5,   # 大網站可用 3-5
    # max_concurrent=10,  # 僅限專用 API
)
```

### 2. 使用非同步版本
```python
import asyncio
from ethical_web_crawler import EthicalCrawler

async def async_crawl():
    crawler = EthicalCrawler()
    # 非同步爬取實作
    pass

# 運行非同步版本
asyncio.run(async_crawl())
```

### 3. 快取 robots.txt
```python
# 系統會自動快取，無需手動處理
# 但可以透過日誌檢視快取狀態
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 🔒 安全性注意事項

1. **永遠遵守 robots.txt**: 除非有明確授權
2. **使用明確的 User-Agent**: 避免偽裝成瀏覽器
3. **控制爬取頻率**: 避免對目標網站造成負擔
4. **尊重版權**: 僅爬取公開且允許的內容
5. **數據保護**: 遵守 GDPR、個資法等法規

## 📞 支援與回饋

### 日誌設定
```python
import logging

# 設定詳細日誌
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename='crawler.log'
)
```

### 回報問題
遇到問題時，請提供：
1. 完整的錯誤訊息
2. 使用的配置參數
3. 目標 URL (如果可以分享)
4. Python 版本和系統資訊

---

## 📄 授權資訊

本專案採用 MIT 授權條款，詳見 LICENSE 檔案。

**最後更新**: 2025-11-28
**版本**: 0.3.0
**作者**: Claude Code

---

*🤖 此文檔由 AI 生成，如有問題請參考原始程式碼或提交 Issue。*