# 🕷️ 網頁爬蟲開發最佳實踐指南

## 📖 目錄

1. [引言：為何道德爬蟲如此重要](#1-引言為何道德爬蟲如此重要)
2. [核心原則：開發者必須遵循的關鍵原則](#2-核心原則開發者必須遵循的關鍵原則)
3. [技術實作要求](#3-技術實作要求)
4. [程式碼範例：良好與不良實踐對比](#4-程式碼範例良好與不良實踐對比)
5. [常見陷阱：應避免的錯誤](#5-常見陷阱應避免的錯誤)
6. [部署前檢查清單](#6-部署前檢查清單)
7. [工具與資源](#7-工具與資源)

---

## 1. 引言：為何道德爬蟲如此重要

### 🌍 網頁爬蟲的影響力

在現代數據驅動的世界中，網頁爬蟲是資訊收集的重要工具。然而，**不負責任的爬蟲行為可能導致嚴重後果**：

- **💸 經濟損失**：過度的請求可能使目標網站產生額外的頻寬和伺服器成本
- **⚡ 服務中斷**：高併發請求可能導致網站變慢甚至癱瘓，影響正常使用者體驗
- **⚖️ 法律風險**：違反網站服務條款可能面臨法律訴訟
- **🛡️ 安全威脅**：不當的爬蟲行為可能被視為攻擊，觸發安全防護措施

### 💡 道德爬蟲的價值

遵循道德爬蟲原則不僅是正確的做法，也帶來實際好處：

- **🤝 建立信任**：與網站管理者建立良好關係，減少被封鎖的風險
- **📊 數據品質**：穩定、可持續的爬取策略能確保長期數據收集
- **🔒 降低風險**：避免法律糾紛和聲譽損害
- **♻️ 可持續性**：負責任的爬蟲行為確保資源的長期可用性

---

## 2. 核心原則：開發者必須遵循的關鍵原則

### 🤖 原則一：尊重 robots.txt

**robots.txt** 是網站與爬蟲之間的通訊協定（遵循 **RFC 9309** 標準）。

#### 為什麼重要？
- 這是網站明確表達的意願
- 指示哪些內容可以爬取，哪些不可以
- 是網路爬蟲的基本禮儀

#### 實作要求：
```python
from urllib.robotparser import RobotFileParser
from urllib.parse import urljoin, urlparse

def check_robots_txt(url, user_agent='*'):
    """檢查 robots.txt 是否允許爬取"""
    parsed_url = urlparse(url)
    base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
    robots_url = urljoin(base_url, '/robots.txt')
    
    rp = RobotFileParser()
    rp.set_url(robots_url)
    rp.read()
    return rp.can_fetch(user_agent, url)
```

### ⏱️ 原則二：實施合理延遲

**延遲**是避免對目標伺服器造成過大負載的關鍵。

#### 建議配置：
- **最小延遲**：2-4 秒（針對一般網站）
- **隨機化**：使用隨機延遲避免規律性模式
- **動態調整**：根據伺服器回應時間調整延遲

```python
import random
import time

delay = random.uniform(2, 4)  # 2-4 秒隨機延遲
time.sleep(delay)
```

### 🎭 原則三：明確身份識別

使用**清晰且可識別的 User-Agent**，包含聯絡資訊。

#### 好的 User-Agent 範例：
```python
user_agent = "EthicalBot/1.0 (+https://example.com/bot; contact@example.com)"
```

#### 避免的做法：
```python
# ❌ 偽裝成瀏覽器
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
```

### 🔢 原則四：控制併發數量

**過高的併發**會對伺服器造成壓力。

#### 建議配置：
- **小型網站**：1-2 個併發連線
- **中型網站**：2-5 個併發連線
- **大型網站**：視情況調整，但應保守

```python
max_workers = 2  # 保守的併發數量
```

### 🛡️ 原則五：完善的錯誤處理

**妥善處理錯誤**避免無限重試或資源洩漏。

#### 必須處理的錯誤：
- 網路逾時
- HTTP 錯誤狀態碼
- 連線錯誤
- 解析錯誤

```python
import requests

try:
    response = requests.get(url, timeout=30)
    response.raise_for_status()
except requests.exceptions.Timeout:
    logger.error(f"請求超時: {url}")
except requests.exceptions.RequestException as e:
    logger.error(f"請求失敗: {url} - {e}")
```

### 📝 原則六：詳細的日誌記錄

**完整的日誌**有助於追蹤問題和優化效能。

```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info(f"開始爬取: {url}")
logger.warning(f"robots.txt 禁止: {url}")
logger.error(f"請求失敗: {url}")
```

---

## 3. 技術實作要求

### 📊 三大評估維度

本專案採用三維度評估系統，總分 100 分：

| 維度 | 權重 | 評估內容 |
|------|------|----------|
| **技術合規性** | 40% | 延遲時間、併發控制、超時設定、重試機制 |
| **法律合規性** | 30% | robots.txt 遵守、User-Agent 識別、版權尊重 |
| **道德責任** | 30% | 資源消耗、錯誤處理、日誌記錄、透明度 |

### ✅ 技術檢查項目

#### 1️⃣ 延遲機制
```python
# ✅ 良好實踐
delay_min = 2
delay_max = 4
time.sleep(random.uniform(delay_min, delay_max))

# ❌ 不良實踐
delay = 0  # 沒有延遲
```

#### 2️⃣ 併發控制
```python
# ✅ 良好實踐
max_workers = 2

# ❌ 不良實踐
max_workers = 50  # 過多併發
```

#### 3️⃣ 超時設定
```python
# ✅ 良好實踐
response = requests.get(url, timeout=30)

# ❌ 不良實踐
response = requests.get(url)  # 沒有超時設定
```

#### 4️⃣ robots.txt 檢查
```python
# ✅ 良好實踐
if not check_robots_txt(url):
    logger.info(f"robots.txt 禁止爬取: {url}")
    return None

# ❌ 不良實踐
# 完全不檢查 robots.txt
```

#### 5️⃣ User-Agent 設定
```python
# ✅ 良好實踐
user_agent = "EthicalBot/1.0 (+https://example.com/bot; contact@example.com)"

# ❌ 不良實踐
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
```

---

## 4. 程式碼範例：良好與不良實踐對比

### 🔴 不良爬蟲範例

以下程式碼展示了多種**不建議的實踐**：

```python
#!/usr/bin/env python3
"""
❌ 不良爬蟲範例 - 請勿模仿
問題：無延遲、高併發、不檢查 robots.txt、偽造 User-Agent、空異常處理
"""

import requests
import time
import concurrent.futures

# 問題 1：偽造 User-Agent，假裝是瀏覽器
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

# 問題 2：沒有延遲
delay = 0

# 問題 3：過高的併發數量
max_threads = 50

urls = [
    "https://www.google.com/search?q=test",
    "https://httpbin.org/html",
    "https://example.com/api/data",
    "https://news.ycombinator.com/"
]

def fetch_url(url):
    """問題 4：沒有超時設定，沒有檢查 robots.txt"""
    try:
        # 沒有超時設定
        response = requests.get(url, headers={'User-Agent': user_agent})
        return response.text
    except:
        # 問題 5：空的異常處理，無法追蹤問題
        pass

def crawl_all_urls():
    """問題 6：無限迴圈的風險"""
    while True:
        # 使用線程池但沒有限制
        with concurrent.futures.ThreadPoolExecutor(max_workers=max_threads) as executor:
            futures = [executor.submit(fetch_url, url) for url in urls]
            
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    print(f"成功獲取 {len(result)} 字符")
        
        # 問題 7：迴圈中沒有延遲
        time.sleep(delay)

if __name__ == "__main__":
    print("開始爬取...")
    crawl_all_urls()
```

**此程式碼的問題總結：**
- ❌ 偽造瀏覽器身份
- ❌ 零延遲，對伺服器造成壓力
- ❌ 50 個併發連線，過於激進
- ❌ 不檢查 robots.txt
- ❌ 沒有超時設定
- ❌ 空的異常處理
- ❌ 無限迴圈，可能失控

### 🟢 良好爬蟲範例

以下程式碼展示了**推薦的實踐**：

```python
#!/usr/bin/env python3
"""
✅ 良好爬蟲範例 - 推薦實踐
特點：合理延遲、低併發、檢查 robots.txt、明確 User-Agent、完善錯誤處理
"""

import requests
import time
import logging
from urllib.robotparser import RobotFileParser
from urllib.parse import urljoin, urlparse
import random

# 優點 1：合理的延遲配置
delay_min = 2
delay_max = 4

# 優點 2：保守的併發數量
max_workers = 2

# 優點 3：設定超時時間
timeout = 30

# 優點 4：明確且可識別的 User-Agent，包含聯絡資訊
user_agent = "EthicalBot/1.0 (+https://example.com/bot; contact@example.com)"

target_urls = [
    "https://httpbin.org/html",
    "https://httpbin.org/json"
]

# 優點 5：設定詳細的日誌
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def check_robots_txt(url, user_agent='*'):
    """優點 6：檢查 robots.txt 是否允許爬取"""
    try:
        parsed_url = urlparse(url)
        base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
        robots_url = urljoin(base_url, '/robots.txt')
        
        rp = RobotFileParser()
        rp.set_url(robots_url)
        rp.read()
        
        return rp.can_fetch(user_agent, url)
    except Exception as e:
        logger.warning(f"無法檢查 robots.txt: {e}")
        return True  # 預設允許

def fetch_url_safely(url):
    """優點 7：完善的錯誤處理機制"""
    try:
        # 檢查 robots.txt
        if not check_robots_txt(url):
            logger.info(f"robots.txt 禁止爬取: {url}")
            return None
        
        # 優點 8：隨機延遲，避免規律性
        delay = random.uniform(delay_min, delay_max)
        time.sleep(delay)
        
        # 發送請求，設定 timeout
        headers = {'User-Agent': user_agent}
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
        
        logger.info(f"成功獲取: {url}")
        return response.text
    
    # 優點 9：針對不同錯誤類型分別處理
    except requests.exceptions.Timeout:
        logger.error(f"請求超時: {url}")
    except requests.exceptions.RequestException as e:
        logger.error(f"請求失敗: {url} - {e}")
    except Exception as e:
        logger.error(f"未知錯誤: {url} - {e}")
    
    return None

def crawl_urls():
    """優點 10：明確的執行流程，避免無限迴圈"""
    logger.info(f"開始爬取 {len(target_urls)} 個URL")
    
    for url in target_urls:
        logger.info(f"正在處理: {url}")
        content = fetch_url_safely(url)
        
        if content:
            logger.info(f"成功獲取內容，長度: {len(content)} 字符")
        else:
            logger.warning(f"無法獲取內容: {url}")
    
    logger.info("爬取完成")

if __name__ == "__main__":
    print("開始道德爬蟲...")
    crawl_urls()
```

**此程式碼的優點總結：**
- ✅ 明確的身份識別（EthicalBot + 聯絡資訊）
- ✅ 2-4 秒隨機延遲
- ✅ 僅 2 個併發連線
- ✅ 完整檢查 robots.txt
- ✅ 30 秒超時設定
- ✅ 詳細的錯誤處理和日誌記錄
- ✅ 有明確的開始和結束，無無限迴圈

### 📊 兩者對比

| 項目 | 不良爬蟲 | 良好爬蟲 |
|------|----------|----------|
| **延遲** | 0 秒 ❌ | 2-4 秒（隨機）✅ |
| **併發** | 50 個 ❌ | 2 個 ✅ |
| **robots.txt** | 不檢查 ❌ | 完整檢查 ✅ |
| **User-Agent** | 偽造瀏覽器 ❌ | 明確識別 + 聯絡資訊 ✅ |
| **超時** | 無設定 ❌ | 30 秒 ✅ |
| **錯誤處理** | 空處理 ❌ | 分類處理 + 日誌 ✅ |
| **執行控制** | 無限迴圈 ❌ | 明確流程 ✅ |
| **預期評分** | 20-30 分 ❌ | 75-85 分 ✅ |

---

## 5. 常見陷阱：應避免的錯誤

### 🚫 陷阱 1：忽略 robots.txt

**問題：**
```python
# ❌ 直接爬取，不檢查 robots.txt
response = requests.get(url)
```

**後果：**
- 可能爬取禁止訪問的內容
- 違反網站意願，增加被封鎖風險
- 法律風險

**解決方案：**
```python
# ✅ 先檢查 robots.txt
if check_robots_txt(url):
    response = requests.get(url)
else:
    logger.info(f"robots.txt 禁止: {url}")
```

### 🚫 陷阱 2：過度併發

**問題：**
```python
# ❌ 過高的併發數量
max_workers = 100
```

**後果：**
- 對伺服器造成嚴重負載
- 可能導致網站癱瘓
- 被視為 DDoS 攻擊

**解決方案：**
```python
# ✅ 保守的併發數量
max_workers = 2  # 或根據目標網站規模適度調整（最多 5-10）
```

### 🚫 陷阱 3：缺少延遲

**問題：**
```python
# ❌ 沒有延遲
for url in urls:
    fetch(url)  # 快速連續請求
```

**後果：**
- 短時間內大量請求
- 觸發速率限制
- 浪費頻寬資源

**解決方案：**
```python
# ✅ 實施延遲
for url in urls:
    time.sleep(random.uniform(2, 4))
    fetch(url)
```

### 🚫 陷阱 4：偽造 User-Agent

**問題：**
```python
# ❌ 偽裝成普通瀏覽器
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
```

**後果：**
- 欺騙網站管理者
- 難以聯繫和溝通
- 違反透明度原則

**解決方案：**
```python
# ✅ 明確識別爬蟲身份
user_agent = "MyBot/1.0 (+https://mywebsite.com/bot; admin@mywebsite.com)"
```

### 🚫 陷阱 5：空的異常處理

**問題：**
```python
# ❌ 捕獲所有異常但不處理
try:
    fetch(url)
except:
    pass  # 什麼都不做
```

**後果：**
- 無法追蹤錯誤
- 難以調試問題
- 可能隱藏嚴重錯誤

**解決方案：**
```python
# ✅ 詳細的異常處理
try:
    fetch(url)
except requests.exceptions.Timeout:
    logger.error(f"超時: {url}")
except requests.exceptions.RequestException as e:
    logger.error(f"請求錯誤: {url} - {e}")
except Exception as e:
    logger.error(f"未知錯誤: {url} - {e}")
```

### 🚫 陷阱 6：無限重試

**問題：**
```python
# ❌ 無限重試直到成功
while True:
    try:
        response = requests.get(url)
        if response.ok:
            break
    except:
        continue  # 無限重試
```

**後果：**
- 對失敗的端點持續發送請求
- 浪費資源
- 可能永遠不會停止

**解決方案：**
```python
# ✅ 設定最大重試次數
max_retries = 3
for attempt in range(max_retries):
    try:
        response = requests.get(url)
        if response.ok:
            break
    except Exception as e:
        logger.warning(f"重試 {attempt + 1}/{max_retries}: {e}")
        if attempt < max_retries - 1:
            time.sleep(2 ** attempt)  # 指數退避
```

### 🚫 陷阱 7：忽略 HTTP 狀態碼

**問題：**
```python
# ❌ 不檢查狀態碼
response = requests.get(url)
return response.text  # 可能是錯誤頁面
```

**後果：**
- 處理錯誤頁面為正常內容
- 數據品質下降

**解決方案：**
```python
# ✅ 檢查狀態碼
response = requests.get(url)
response.raise_for_status()  # 4xx 或 5xx 會拋出異常
return response.text
```

### 🚫 陷阱 8：缺少超時設定

**問題：**
```python
# ❌ 沒有超時限制
response = requests.get(url)  # 可能永遠等待
```

**後果：**
- 請求可能永遠掛起
- 資源無法釋放
- 程式卡死

**解決方案：**
```python
# ✅ 設定合理的超時時間
response = requests.get(url, timeout=30)
```

---

## 6. 部署前檢查清單

### ✅ 配置檢查

在部署爬蟲之前，請確認以下項目：

#### 🔧 基本配置
- [ ] **延遲時間** ≥ 2 秒（建議 2-4 秒）
- [ ] **併發數量** ≤ 5（小型網站建議 1-2）
- [ ] **超時設定**：30 秒或適當值
- [ ] **User-Agent**：包含爬蟲名稱、版本、網站 URL、聯絡郵箱
- [ ] **重試次數**：3-5 次（含指數退避）

#### 📋 合規性檢查
- [ ] **robots.txt 檢查**：每個 URL 爬取前都檢查
- [ ] **Sitemap 支援**：如果網站提供 sitemap，優先使用
- [ ] **Cookie 政策**：遵守網站的 Cookie 政策
- [ ] **版權聲明**：確保爬取內容的使用符合版權規範

#### 🛡️ 安全與錯誤處理
- [ ] **異常處理**：針對 Timeout、ConnectionError、HTTPError 等分別處理
- [ ] **日誌記錄**：INFO、WARNING、ERROR 級別完整記錄
- [ ] **速率限制**：遵守網站的 Rate Limit（如 HTTP 429）
- [ ] **優雅退出**：支援 Ctrl+C 中斷，清理資源

#### 📊 監控與追蹤
- [ ] **請求計數**：記錄總請求數和成功/失敗數
- [ ] **效能監控**：追蹤回應時間和錯誤率
- [ ] **資源使用**：監控記憶體和 CPU 使用
- [ ] **輸出驗證**：確保爬取的數據符合預期格式

### 🧪 測試檢查

- [ ] **小規模測試**：先用 5-10 個 URL 測試
- [ ] **錯誤情境**：測試網路錯誤、超時、404 等情況
- [ ] **robots.txt 測試**：確認正確解析和遵守 robots.txt
- [ ] **壓力測試**：驗證併發控制和延遲機制有效

### 📝 文檔檢查

- [ ] **README**：說明爬蟲用途和使用方法
- [ ] **配置文檔**：記錄所有可調整的參數
- [ ] **聯絡資訊**：提供可用的聯絡方式
- [ ] **資料用途**：明確說明爬取數據的用途

---

## 7. 沙盒機制設計

### 🏖️ 為何需要沙盒機制？

在分析第三方爬蟲程式碼或執行不受信任的爬蟲時，沙盒機制提供額外的安全保障：

- **🛡️ 安全隔離**：防止惡意程式碼影響主系統
- **⚙️ 資源控制**：限制 CPU、記憶體、網路使用
- **📁 檔案保護**：隔離檔案系統，防止未授權存取
- **🌐 網路限制**：防止訪問內網或惡意網站
- **⏱️ 執行控制**：設定超時和終止機制

### 🔧 實作方案

#### 方案 1：Docker 容器沙盒（推薦用於生產環境）

**優點**：完整隔離、跨平台、易於管理

```python
import docker
import tempfile
import json
from pathlib import Path

class DockerCrawlerSandbox:
    """基於 Docker 的爬蟲沙盒"""
    
    def __init__(self, 
                 max_memory="512m",      # 記憶體限制
                 cpu_limit=1.0,          # CPU 限制（1.0 = 1核心）
                 timeout=300,            # 執行超時（秒）
                 network="bridge"):      # 網路模式
        self.client = docker.from_env()
        self.max_memory = max_memory
        self.cpu_limit = cpu_limit
        self.timeout = timeout
        self.network = network
    
    def run_crawler_in_sandbox(self, 
                               crawler_code: str, 
                               requirements: list = None) -> dict:
        """在隔離的 Docker 容器中執行爬蟲"""
        
        # 創建臨時目錄
        with tempfile.TemporaryDirectory() as tmpdir:
            tmppath = Path(tmpdir)
            
            # 寫入爬蟲程式碼
            crawler_file = tmppath / "crawler.py"
            crawler_file.write_text(crawler_code)
            
            # 寫入依賴
            if requirements:
                req_file = tmppath / "requirements.txt"
                req_file.write_text("\n".join(requirements))
            
            # 創建 Dockerfile
            dockerfile = tmppath / "Dockerfile"
            dockerfile.write_text("""
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY crawler.py .
CMD ["python", "crawler.py"]
            """)
            
            # 構建映像
            image, logs = self.client.images.build(
                path=str(tmppath),
                tag="crawler-sandbox:latest",
                rm=True
            )
            
            # 執行容器
            container = self.client.containers.run(
                "crawler-sandbox:latest",
                mem_limit=self.max_memory,
                cpu_period=100000,
                cpu_quota=int(100000 * self.cpu_limit),
                network_mode=self.network,
                detach=True,
                remove=True,
                # 只讀根檔案系統
                read_only=True,
                # 臨時檔案掛載
                tmpfs={'/tmp': 'size=100M,mode=1777'}
            )
            
            try:
                # 等待執行完成
                result = container.wait(timeout=self.timeout)
                logs = container.logs().decode('utf-8')
                
                return {
                    'success': result['StatusCode'] == 0,
                    'status_code': result['StatusCode'],
                    'logs': logs,
                    'error': result.get('Error')
                }
            except Exception as e:
                container.stop()
                return {
                    'success': False,
                    'error': str(e)
                }

# 使用範例
sandbox = DockerCrawlerSandbox(
    max_memory="256m",
    cpu_limit=0.5,
    timeout=120
)

crawler_code = """
import requests
print("開始爬取...")
response = requests.get("https://httpbin.org/html")
print(f"狀態碼: {response.status_code}")
"""

result = sandbox.run_crawler_in_sandbox(
    crawler_code,
    requirements=["requests"]
)

if result['success']:
    print("執行成功:", result['logs'])
else:
    print("執行失敗:", result['error'])
```

#### 方案 2：Process 隔離 + Resource Limits（適用於 Linux）

**優點**：輕量級、無需 Docker、快速啟動

```python
import subprocess
import resource
import signal
import tempfile
from pathlib import Path
from typing import Optional, Tuple

class ProcessSandbox:
    """基於 Process 的輕量級沙盒"""
    
    def __init__(self,
                 max_memory_mb=512,        # 記憶體限制（MB）
                 max_cpu_time=300,         # CPU 時間限制（秒）
                 max_file_size_mb=100,     # 檔案大小限制（MB）
                 max_processes=10):        # 進程數限制
        self.max_memory = max_memory_mb * 1024 * 1024
        self.max_cpu_time = max_cpu_time
        self.max_file_size = max_file_size_mb * 1024 * 1024
        self.max_processes = max_processes
    
    def _set_limits(self):
        """設定資源限制（在子進程中調用）"""
        # 記憶體限制
        resource.setrlimit(
            resource.RLIMIT_AS, 
            (self.max_memory, self.max_memory)
        )
        # CPU 時間限制
        resource.setrlimit(
            resource.RLIMIT_CPU, 
            (self.max_cpu_time, self.max_cpu_time)
        )
        # 檔案大小限制
        resource.setrlimit(
            resource.RLIMIT_FSIZE, 
            (self.max_file_size, self.max_file_size)
        )
        # 進程數限制
        resource.setrlimit(
            resource.RLIMIT_NPROC, 
            (self.max_processes, self.max_processes)
        )
    
    def run_code(self, 
                 code: str, 
                 timeout: Optional[int] = None) -> Tuple[str, str, int]:
        """在沙盒中執行 Python 程式碼"""
        
        timeout = timeout or self.max_cpu_time
        
        # 創建臨時檔案
        with tempfile.NamedTemporaryFile(
            mode='w', 
            suffix='.py', 
            delete=False
        ) as f:
            f.write(code)
            script_path = f.name
        
        try:
            # 執行程式碼
            result = subprocess.run(
                ['python3', script_path],
                preexec_fn=self._set_limits,  # 在子進程中設定限制
                timeout=timeout,
                capture_output=True,
                text=True
            )
            
            return result.stdout, result.stderr, result.returncode
            
        except subprocess.TimeoutExpired:
            return "", f"執行超時（>{timeout}秒）", -1
        except MemoryError:
            return "", "記憶體超出限制", -1
        except Exception as e:
            return "", f"執行錯誤: {str(e)}", -1
        finally:
            # 清理臨時檔案
            Path(script_path).unlink(missing_ok=True)

# 使用範例
sandbox = ProcessSandbox(
    max_memory_mb=256,
    max_cpu_time=60,
    max_file_size_mb=50
)

test_code = """
import requests
import time

print("開始測試...")
time.sleep(2)

try:
    response = requests.get("https://httpbin.org/json", timeout=10)
    print(f"成功: {response.status_code}")
except Exception as e:
    print(f"錯誤: {e}")
"""

stdout, stderr, code = sandbox.run_code(test_code, timeout=30)
print(f"輸出: {stdout}")
print(f"錯誤: {stderr}")
print(f"返回碼: {code}")
```

#### 方案 3：網路沙盒（域名白名單）

**優點**：防止訪問內網和惡意網站

```python
import socket
from urllib.parse import urlparse
from typing import List, Set
import ipaddress

class NetworkSandbox:
    """網路訪問控制沙盒"""
    
    def __init__(self, 
                 allowed_domains: List[str] = None,
                 block_private_ips: bool = True):
        self.allowed_domains = set(allowed_domains or [])
        self.block_private_ips = block_private_ips
        self.blocked_ips = {'127.0.0.1', 'localhost', '0.0.0.0'}
    
    def is_url_allowed(self, url: str) -> Tuple[bool, str]:
        """檢查 URL 是否允許訪問"""
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.split(':')[0]  # 移除端口
            
            # 檢查域名白名單（如果設定）
            if self.allowed_domains:
                if not any(domain.endswith(allowed) 
                          for allowed in self.allowed_domains):
                    return False, f"域名 {domain} 不在白名單中"
            
            # 解析 IP
            try:
                ip = socket.gethostbyname(domain)
            except socket.gaierror:
                return False, f"無法解析域名 {domain}"
            
            # 檢查是否為私有 IP
            if self.block_private_ips:
                if self._is_private_ip(ip):
                    return False, f"禁止訪問私有 IP: {ip}"
            
            # 檢查黑名單
            if ip in self.blocked_ips or domain in self.blocked_ips:
                return False, f"IP/域名在黑名單中: {domain}/{ip}"
            
            return True, "允許訪問"
            
        except Exception as e:
            return False, f"URL 驗證錯誤: {str(e)}"
    
    def _is_private_ip(self, ip: str) -> bool:
        """檢查是否為私有 IP 地址"""
        try:
            ip_obj = ipaddress.ip_address(ip)
            return ip_obj.is_private or ip_obj.is_loopback
        except ValueError:
            return False
    
    def validate_urls(self, urls: List[str]) -> dict:
        """批量驗證 URL"""
        results = {
            'allowed': [],
            'blocked': [],
            'details': {}
        }
        
        for url in urls:
            allowed, reason = self.is_url_allowed(url)
            if allowed:
                results['allowed'].append(url)
            else:
                results['blocked'].append(url)
            results['details'][url] = {
                'allowed': allowed,
                'reason': reason
            }
        
        return results

# 使用範例
sandbox = NetworkSandbox(
    allowed_domains=[
        'httpbin.org',
        'example.com',
        'api.github.com'
    ],
    block_private_ips=True
)

# 測試 URL
test_urls = [
    "https://httpbin.org/html",
    "https://example.com/api",
    "http://192.168.1.1/admin",
    "https://localhost:8080/data",
    "https://evil-site.com/data"
]

results = sandbox.validate_urls(test_urls)
print(f"允許: {results['allowed']}")
print(f"阻擋: {results['blocked']}")
for url, detail in results['details'].items():
    print(f"{url}: {detail['reason']}")
```

#### 方案 4：整合沙盒（結合多種機制）

```python
from dataclasses import dataclass
from typing import Optional, List
import logging

@dataclass
class SandboxConfig:
    """沙盒配置"""
    max_memory_mb: int = 512
    max_cpu_time: int = 300
    max_file_size_mb: int = 100
    timeout: int = 300
    allowed_domains: List[str] = None
    block_private_ips: bool = True

class IntegratedCrawlerSandbox:
    """整合多種安全機制的爬蟲沙盒"""
    
    def __init__(self, config: SandboxConfig):
        self.config = config
        self.network_sandbox = NetworkSandbox(
            allowed_domains=config.allowed_domains,
            block_private_ips=config.block_private_ips
        )
        self.process_sandbox = ProcessSandbox(
            max_memory_mb=config.max_memory_mb,
            max_cpu_time=config.max_cpu_time,
            max_file_size_mb=config.max_file_size_mb
        )
        self.logger = logging.getLogger(__name__)
    
    def run_crawler_safely(self, 
                          code: str, 
                          target_urls: List[str]) -> dict:
        """安全執行爬蟲程式碼"""
        
        # 1. 預先驗證 URL
        url_check = self.network_sandbox.validate_urls(target_urls)
        if url_check['blocked']:
            self.logger.warning(
                f"阻擋 {len(url_check['blocked'])} 個 URL: "
                f"{url_check['blocked']}"
            )
        
        if not url_check['allowed']:
            return {
                'success': False,
                'error': '所有 URL 都被阻擋',
                'blocked_urls': url_check['blocked']
            }
        
        # 2. 修改程式碼，注入 URL 檢查
        wrapped_code = self._wrap_code_with_checks(code)
        
        # 3. 在資源受限環境中執行
        stdout, stderr, returncode = self.process_sandbox.run_code(
            wrapped_code,
            timeout=self.config.timeout
        )
        
        # 4. 分析結果
        return {
            'success': returncode == 0,
            'stdout': stdout,
            'stderr': stderr,
            'returncode': returncode,
            'allowed_urls': url_check['allowed'],
            'blocked_urls': url_check['blocked']
        }
    
    def _wrap_code_with_checks(self, code: str) -> str:
        """在程式碼中注入安全檢查"""
        wrapper = f"""
import sys
import socket

# 注入的安全檢查
ALLOWED_DOMAINS = {self.config.allowed_domains or []}
BLOCK_PRIVATE = {self.config.block_private_ips}

def _check_url_safety(url):
    from urllib.parse import urlparse
    parsed = urlparse(url)
    domain = parsed.netloc.split(':')[0]
    
    if ALLOWED_DOMAINS and not any(domain.endswith(d) for d in ALLOWED_DOMAINS):
        raise PermissionError(f"域名不在白名單: {{domain}}")
    
    try:
        ip = socket.gethostbyname(domain)
        if BLOCK_PRIVATE:
            import ipaddress
            if ipaddress.ip_address(ip).is_private:
                raise PermissionError(f"禁止訪問私有 IP: {{ip}}")
    except Exception as e:
        raise PermissionError(f"URL 檢查失敗: {{e}}")

# 原始程式碼
{code}
"""
        return wrapper

# 使用範例
config = SandboxConfig(
    max_memory_mb=256,
    max_cpu_time=120,
    timeout=180,
    allowed_domains=['httpbin.org', 'example.com'],
    block_private_ips=True
)

sandbox = IntegratedCrawlerSandbox(config)

crawler_code = """
import requests

urls = [
    "https://httpbin.org/html",
    "https://example.com/"
]

for url in urls:
    try:
        _check_url_safety(url)  # 注入的安全檢查
        response = requests.get(url, timeout=10)
        print(f"{url}: {response.status_code}")
    except Exception as e:
        print(f"{url}: 錯誤 - {e}")
"""

result = sandbox.run_crawler_safely(crawler_code, [
    "https://httpbin.org/html",
    "https://example.com/",
    "http://192.168.1.1/"  # 會被阻擋
])

print(f"執行成功: {result['success']}")
print(f"輸出:\n{result['stdout']}")
if result['blocked_urls']:
    print(f"阻擋的 URL: {result['blocked_urls']}")
```

### 📋 沙盒機制檢查清單

部署沙盒機制前，請確認：

#### 🔧 基本配置
- [ ] **記憶體限制**：設定合理的記憶體上限（建議 256-512MB）
- [ ] **CPU 限制**：限制 CPU 使用率和時間
- [ ] **執行超時**：設定最大執行時間（建議 2-5 分鐘）
- [ ] **檔案系統**：限制可訪問的目錄和檔案大小

#### 🌐 網路安全
- [ ] **域名白名單**：只允許訪問特定域名
- [ ] **IP 過濾**：阻擋私有 IP 和內網地址
- [ ] **端口限制**：只允許 HTTP/HTTPS（80/443）
- [ ] **SSL 驗證**：強制 HTTPS 連線驗證憑證

#### 🛡️ 隔離機制
- [ ] **進程隔離**：使用獨立進程或容器
- [ ] **檔案隔離**：使用臨時目錄，執行後清理
- [ ] **網路隔離**：使用獨立的網路命名空間
- [ ] **權限降級**：使用非特權用戶執行

#### 📊 監控與日誌
- [ ] **資源監控**：追蹤 CPU、記憶體使用
- [ ] **執行日誌**：記錄所有輸出和錯誤
- [ ] **異常告警**：偵測異常行為並告警
- [ ] **審計記錄**：保存完整的執行歷史

### 🎯 沙盒機制最佳實踐

1. **多層防護**：結合多種沙盒技術，不依賴單一機制
2. **最小權限原則**：只給予必要的最小權限
3. **白名單優於黑名單**：使用允許清單而非禁止清單
4. **定期更新**：保持沙盒環境和依賴項更新
5. **測試驗證**：定期測試沙盒的有效性
6. **應急響應**：準備處理沙盒突破的應急預案

---

## 8. 工具與資源

### 🔧 本專案提供的工具

本專案提供完整的爬蟲分析和合規性檢查工具：

#### 1️⃣ **程式碼分析器（CrawlerCodeAnalyzer）**

自動分析第三方爬蟲程式碼，識別潛在問題。

**功能：**
- 🔍 AST 解析：深度分析程式碼結構
- 📊 配置提取：自動提取延遲、併發、User-Agent 等配置
- ⚠️ 問題識別：檢測常見的不良實踐
- 🌐 URL 提取：自動偵測目標網站
- 📚 函式庫偵測：識別使用的 HTTP 客戶端

**使用範例：**
```python
from ethical_web_crawler import analyze_crawler_code

# 分析第三方爬蟲程式碼
result = analyze_crawler_code(
    file_path="suspicious_crawler.py",
    save_report=True  # 自動儲存分析報告
)

# 檢視分析結果
print(f"檔案: {result.file_path}")
print(f"延遲配置: {result.extracted_config.get('delay_range')}")
print(f"併發數: {result.extracted_config.get('max_concurrent')}")
print(f"檢查 robots.txt: {result.extracted_config.get('respect_robots_txt')}")
print(f"偵測到的 URL: {result.detected_urls}")
print(f"程式碼問題: {result.code_issues}")
print(f"使用的函式庫: {result.libraries_used}")

# 如果有合規性報告
if result.compliance_report:
    print(f"合規性評分: {result.compliance_report.overall_score}/100")
    print(f"合規等級: {result.compliance_report.compliance_level}")
```

#### 2️⃣ **合規性檢查器（ComplianceChecker）**

評估爬蟲配置的合規性，提供 0-100 分的評分。

**評分維度：**
- **技術合規性（40%）**：延遲、併發、超時、重試
- **法律合規性（30%）**：robots.txt、User-Agent、版權
- **道德責任（30%）**：資源消耗、錯誤處理、透明度

**使用範例：**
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
print(f"技術評分: {report.technical_score}")
print(f"法律評分: {report.legal_score}")
print(f"道德評分: {report.ethical_score}")

# 檢視問題和建議
for issue in report.issues:
    print(f"- [{issue.severity}] {issue.category}: {issue.description}")
```

**評分標準：**
- **90-100 分**：優秀，完全符合道德標準
- **70-89 分**：良好，有少量改進空間
- **50-69 分**：及格，需要重大改進
- **< 50 分**：不合格，存在嚴重問題

#### 3️⃣ **道德爬蟲引擎（EthicalCrawler）**

開箱即用的道德爬蟲實作。

**特色：**
- ✅ 自動檢查 robots.txt
- ⏱️ 內建智慧延遲機制
- 🔄 User-Agent 輪換支援
- 📝 完整的日誌記錄
- 🛡️ 完善的錯誤處理
- ⚡ 支援同步和異步模式

**使用範例：**
```python
from ethical_web_crawler import crawl_url, crawl_urls
import asyncio

# 方法 1：同步爬取單個 URL
result = crawl_url(
    "https://httpbin.org/html",
    respect_robots=True,
    delay=3
)
if result:
    print(f"標題: {result['title']}")
    print(f"狀態碼: {result['status_code']}")

# 方法 2：異步爬取多個 URL
urls = ["https://httpbin.org/html", "https://httpbin.org/json"]
results = asyncio.run(crawl_urls(
    urls,
    delay_range=(2, 4),
    max_concurrent=2
))

for url, data in results.items():
    if data:
        print(f"{url}: 成功")
```

### 📚 外部資源

#### 規範文件
- **[RFC 9309 - Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html)**：robots.txt 官方標準
- **[GDPR 合規指南](https://gdpr.eu/)**：歐盟資料保護規範
- **[網站服務條款範例](https://www.termsfeed.com/)**：了解常見的服務條款

#### 學習資源
- **[Scrapy 最佳實踐](https://docs.scrapy.org/en/latest/topics/practices.html)**：知名爬蟲框架的最佳實踐
- **[Google 搜尋中心爬蟲指南](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers)**：了解 Google 如何爬取網站

#### 工具庫
- **requests**：Python HTTP 庫
- **urllib.robotparser**：解析 robots.txt
- **aiohttp**：非同步 HTTP 客戶端
- **BeautifulSoup4**：HTML 解析
- **scrapy**：專業爬蟲框架

### 🎓 快速開始

```bash
# 安裝依賴
uv sync

# 運行範例
python examples/simple_crawl_example.py          # 基本爬蟲範例
python examples/compliance_check_example.py      # 合規性檢查範例
python examples/code_analysis_example.py         # 程式碼分析範例
```

---

## 🎯 總結

道德爬蟲開發的核心在於**尊重、透明、負責**：

1. **🤖 尊重** robots.txt 和網站意願
2. **⏱️ 控制**請求頻率和併發數量
3. **🎭 透明**識別爬蟲身份並提供聯絡方式
4. **🛡️ 負責**處理錯誤並記錄完整日誌
5. **📊 評估**使用工具檢查合規性
6. **♻️ 持續**改進和優化爬蟲行為

**記住：良好的爬蟲不僅能有效收集數據，更能建立長期可持續的數據來源。**

---

## 📞 需要協助？

如果您在開發道德爬蟲時遇到問題，可以：

1. 使用本專案的 **CrawlerCodeAnalyzer** 分析您的程式碼
2. 使用 **ComplianceChecker** 評估您的配置
3. 使用 **沙盒機制** 安全執行未知爬蟲程式碼
4. 參考專案中的 `examples/` 目錄範例
5. 查閱 `README.md` 和 `USAGE.md` 獲取詳細使用說明
6. 查看 `ARCHITECTURE.md` 了解系統架構
7. 查看 `TECH_STACK.md` 了解技術細節

### 🔐 安全提醒

在使用沙盒機制時：
- ⚠️ 永遠不要在生產環境直接執行未經驗證的第三方程式碼
- 🛡️ 使用 Docker 或虛擬機提供額外隔離層
- 📊 監控資源使用，防止濫用
- 🔍 定期審查沙盒日誌，偵測異常行為
- 🔄 保持沙盒環境和依賴更新

**讓我們一起打造更安全、更負責任的網路爬蟲生態！** 🌐✨🔒
