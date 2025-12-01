# 🔧 技術棧摘要

## 📊 概覽

道德爬蟲系統採用現代 Python 生態系統，提供高效能、安全且符合規範的網路爬蟲解決方案。

## 🐍 核心技術

### 運行環境
| 技術 | 版本 | 用途 |
|------|------|------|
| **Python** | 3.10+ | 主要程式語言 |
| **uv** | 0.5.0+ | 現代套件管理器 |

### HTTP & 網路處理
| 套件 | 版本 | 用途 | 特性 |
|------|------|------|------|
| **aiohttp** | 3.13.2+ | 非同步 HTTP 客戶端 | • async/await 語法<br>• 連接池管理<br>• SSL/TLS 支援 |
| **requests** | 2.32.5+ | 同步 HTTP 客戶端 | • 簡單易用<br>• Session 管理<br>• 認證支援 |
| **fake-useragent** | 2.2.0+ | User-Agent 生成 | • 真實瀏覽器 Agent<br>• 定期更新<br>• 隨機選擇 |

### HTML/XML 處理
| 套件 | 版本 | 用途 | 特性 |
|------|------|------|------|
| **beautifulsoup4** | 4.14.2+ | HTML 解析 | • CSS 選擇器<br>• 樹狀導航<br>• 靈活解析 |
| **lxml** | 6.0.2+ | 高效能解析器 | • XPath 支援<br>• C 語言加速<br>• XSLT 轉換 |

### 程式碼分析
| 模組 | 類型 | 用途 | 特性 |
|------|------|------|------|
| **ast** | 內建 | 抽象語法樹 | • Python 語法解析<br>• 節點遍歷<br>• 程式碼理解 |
| **re** | 內建 | 正則表達式 | • 模式匹配<br>• 文字擷取<br>• 驗證功能 |
| **importlib** | 內建 | 動態匯入 | • 模組載入<br>• 套件發現<br>• 程式碼執行 |

### 標準與協定
| 模組 | 類型 | 用途 | 特性 |
|------|------|------|------|
| **urllib.robotparser** | 內建 | robots.txt 解析 | • RFC 9309 支援<br>• 規則驗證<br>• 權限檢查 |
| **dataclasses** | 內建 | 資料結構 | • 型別提示<br>• 自動方法生成<br>• 不可變物件 |
| **logging** | 內建 | 日誌記錄 | • 分級記錄<br>• 格式化輸出<br>• 多輸出支援 |

## 🏗️ 架構層次

```
┌─────────────────────────────────────────┐
│           應用層 (Application)            │  ← 使用者介面
├─────────────────────────────────────────┤
│           業務邏輯層 (Business)            │  ← 核心功能
│  • EthicalCrawler                      │
│  • ComplianceChecker                   │
│  • CodeAnalyzer                        │
├─────────────────────────────────────────┤
│           服務層 (Service)                │  ← HTTP & 解析
│  • aiohttp/requests                    │
│  • BeautifulSoup4/lxml                 │
├─────────────────────────────────────────┤
│           基礎設施層 (Infrastructure)      │  ← 標準庫
│  • ast, re, urllib, logging           │
└─────────────────────────────────────────┘
```

## ⚡ 效能特性

| 特性 | 實現技術 | 效能提升 |
|------|----------|----------|
| **非同步處理** | asyncio + aiohttp | 🚀 高併發 |
| **連接復用** | Session 管理 | ⚡ 減少開銷 |
| **智能快取** | robots.txt 快取 | 💾 避免重複 |
| **記憶體優化** | 串流處理 | 🔧 控制使用 |
| **CPU 加速** | C 擴展 (lxml) | 💪 解析加速 |

## 🔒 安全性設計

### 安全層次
```
Security Stack
├── RFC 9309 Compliance      (robots.txt 強制遵守)
├── Identity Transparency    (明確 User-Agent)
├── Rate Limiting           (智能延遲策略)
├── Input Validation        (URL 和配置檢查)
└── Error Handling          (安全異常處理)
```

### 合規性框架
| 類型 | 權重 | 檢查項目 |
|------|------|----------|
| **技術合規** | 40% | 延遲、併發、超時 |
| **法律合規** | 30% | robots.txt、身份 |
| **道德合規** | 30% | 頻率、負載、目的 |

## 📦 依賴管理

### uv 工作流程
```bash
# 專案初始化
uv init

# 安裝依賴
uv add aiohttp beautifulsoup4 lxml

# 開發依賴
uv add --dev pytest ruff black

# 執行程式
uv run python src/main.py

# 執行測試
uv run pytest
```

### 套件鎖定
- `uv.lock` - 精確版本鎖定
- `pyproject.toml` - 專案配置
- 可重現的建置環境

## 🚀 部署選項

### 開發環境
```bash
# 本地開發
python 3.10+ + uv
IDE: VS Code / PyCharm
Debug: 內建 logging
```

### 生產環境
```dockerfile
# Docker 容器
FROM python:3.10-alpine
COPY . /app
RUN pip install uv && uv sync
CMD ["uv", "run", "python", "src/main.py"]
```

### Kubernetes
```yaml
# k8s 部署
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ethical-crawler
spec:
  replicas: 3
  template:
    spec:
      containers:
      - name: crawler
        image: ethical-crawler:latest
        resources:
          limits:
            memory: "512Mi"
            cpu: "500m"
```

## 📊 效能基準

### 典型效能指標
| 操作 | 時間 | 資源使用 |
|------|------|----------|
| robots.txt 檢查 | <100ms | 10MB RAM |
| 單一 URL 爬取 | 2-5s | 20MB RAM |
| 程式碼分析 | <500ms | 50MB RAM |
| 合規性檢查 | <200ms | 30MB RAM |

### 擴展性指標
| 併發數 | 記憶體使用 | CPU 使用 | 建議場景 |
|--------|------------|----------|----------|
| 1-2 | 50-100MB | 10-20% | 小規模爬取 |
| 3-5 | 100-200MB | 20-40% | 一般使用 |
| 6-10 | 200-500MB | 40-70% | 大量爬取 |

## 🔧 開發工具鏈

### 程式碼品質
```bash
# 格式化
uv run black src/

# 檢查
uv run ruff check src/

# 型別檢查
uv run mypy src/
```

### 測試框架
```bash
# 單元測試
uv run pytest tests/

# 覆蓋率
uv run pytest --cov=src
```

## 🌐 相容性

### Python 版本支援
- ✅ Python 3.10
- ✅ Python 3.11
- ✅ Python 3.12
- 🔄 Python 3.13 (測試中)

### 作業系統支援
- ✅ Linux (Ubuntu 20.04+)
- ✅ macOS (10.15+)
- ✅ Windows (10+)

### 架構支援
- ✅ x86_64
- ✅ ARM64 (Apple Silicon)
- 🔄 ARM32 (有限支援)

---

**技術棧版本**: v1.0
**最後更新**: 2025-11-28
**維護者**: Claude Code