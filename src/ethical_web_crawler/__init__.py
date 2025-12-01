"""
Ethical Web Crawler - 符合國際規範的爬蟲程式庫

這是一個遵守 robots.txt 規範、實施延遲策略、
並採用最佳實踐的道德爬蟲程式庫。

主要功能:
- 自動檢查並遵守 robots.txt 規範
- 智慧延遲和速率限制
- User-Agent 輪換
- 併發請求處理
- 異常處理和重試機制
- 全面的合規性檢查工具
- 爬蟲程式碼分析器
"""

from .ethical_crawler import EthicalCrawler, crawl_url, crawl_urls
from .compliance_checker import (
    CrawlerComplianceChecker,
    check_crawler_compliance,
    ComplianceReport,
    ComplianceIssue,
    ComplianceLevel
)
from .code_analyzer import (
    CrawlerCodeAnalyzer,
    analyze_crawler_code,
    CodeAnalysisResult
)

__version__ = "0.3.0"
__author__ = "Claude Code"
__license__ = "MIT"

__all__ = [
    "EthicalCrawler",
    "crawl_url",
    "crawl_urls",
    "CrawlerComplianceChecker",
    "check_crawler_compliance",
    "ComplianceReport",
    "ComplianceIssue",
    "ComplianceLevel",
    "CrawlerCodeAnalyzer",
    "analyze_crawler_code",
    "CodeAnalysisResult"
]
