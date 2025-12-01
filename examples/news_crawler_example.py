#!/usr/bin/env python3
"""
新聞網站爬蟲範例

這個範例展示如何使用 EthicalCrawler 爬取新聞網站
包含標題、內容、發佈時間等資訊的提取
"""

import asyncio
import logging
import sys
import os
import re
from datetime import datetime
from typing import List, Dict, Optional

# 添加 src 目錄到 Python 路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from ethical_web_crawler import EthicalCrawler


class NewsCrawler:
    """新聞爬蟲類"""

    def __init__(self):
        self.crawler = EthicalCrawler(
            delay_range=(2, 4),      # 新聞網站需要更長延遲
            max_concurrent=2,        # 較少的併發數以示尊重
            respect_robots_txt=True,
            session_timeout=30
        )

        # 設定日誌
        self.logger = logging.getLogger(__name__)

    def extract_news_info(self, result: Dict) -> Optional[Dict]:
        """
        從爬取結果中提取新聞資訊

        Args:
            result: 爬取結果字典

        Returns:
            包含新聞資訊的字典或 None
        """
        if not result or not result.get('soup'):
            return None

        soup = result['soup']
        news_info = {
            'url': result['url'],
            'title': None,
            'content': None,
            'publish_date': None,
            'author': None,
            'tags': [],
            'crawl_timestamp': datetime.fromtimestamp(result['timestamp'])
        }

        try:
            # 提取標題 (多種可能的選擇器)
            title_selectors = [
                'h1',
                '.article-title',
                '.news-title',
                '.post-title',
                'title'
            ]

            for selector in title_selectors:
                title_element = soup.select_one(selector)
                if title_element and title_element.get_text().strip():
                    news_info['title'] = title_element.get_text().strip()
                    break

            # 提取內容
            content_selectors = [
                '.article-content',
                '.news-content',
                '.post-content',
                '.content',
                'article p',
                '.entry-content p'
            ]

            content_paragraphs = []
            for selector in content_selectors:
                elements = soup.select(selector)
                if elements:
                    content_paragraphs = [p.get_text().strip() for p in elements if p.get_text().strip()]
                    break

            if content_paragraphs:
                news_info['content'] = '\n\n'.join(content_paragraphs)

            # 提取發佈日期
            date_selectors = [
                '[datetime]',
                '.publish-date',
                '.news-date',
                '.post-date',
                '.date'
            ]

            for selector in date_selectors:
                date_element = soup.select_one(selector)
                if date_element:
                    # 嘗試從 datetime 屬性或文本中提取日期
                    date_text = date_element.get('datetime') or date_element.get_text().strip()
                    if date_text:
                        news_info['publish_date'] = self._parse_date(date_text)
                        break

            # 提取作者
            author_selectors = [
                '.author',
                '.news-author',
                '.post-author',
                '[rel="author"]'
            ]

            for selector in author_selectors:
                author_element = soup.select_one(selector)
                if author_element and author_element.get_text().strip():
                    news_info['author'] = author_element.get_text().strip()
                    break

            # 提取標籤
            tag_selectors = [
                '.tags a',
                '.news-tags a',
                '.post-tags a',
                '.tag'
            ]

            for selector in tag_selectors:
                tag_elements = soup.select(selector)
                if tag_elements:
                    news_info['tags'] = [tag.get_text().strip() for tag in tag_elements]
                    break

            return news_info

        except Exception as e:
            self.logger.error(f"提取新聞資訊時發生錯誤: {e}")
            return news_info

    def _parse_date(self, date_text: str) -> Optional[str]:
        """解析日期字符串"""
        try:
            # 常見的日期格式
            date_patterns = [
                r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}',  # ISO format
                r'\d{4}-\d{2}-\d{2}',                     # YYYY-MM-DD
                r'\d{2}/\d{2}/\d{4}',                     # MM/DD/YYYY
                r'\d{4}/\d{2}/\d{2}',                     # YYYY/MM/DD
            ]

            for pattern in date_patterns:
                match = re.search(pattern, date_text)
                if match:
                    return match.group()

        except Exception:
            pass

        return date_text[:50] if date_text else None  # 返回前50個字符作為備用

    async def crawl_news_urls(self, urls: List[str]) -> List[Dict]:
        """
        爬取新聞 URL 列表

        Args:
            urls: 新聞 URL 列表

        Returns:
            新聞資訊列表
        """
        self.logger.info(f"開始爬取 {len(urls)} 個新聞 URL")

        # 使用爬蟲爬取所有 URL
        results = await self.crawler.crawl_multiple_urls(urls)

        # 處理結果並提取新聞資訊
        news_articles = []
        for i, result in enumerate(results):
            if result:
                news_info = self.extract_news_info(result)
                if news_info:
                    news_articles.append(news_info)
                    self.logger.info(f"成功提取新聞 {i+1}: {news_info.get('title', 'N/A')}")
                else:
                    self.logger.warning(f"無法提取新聞資訊 {i+1}: {urls[i]}")
            else:
                self.logger.error(f"爬取失敗 {i+1}: {urls[i]}")

        self.logger.info(f"爬取完成，成功獲得 {len(news_articles)} 篇新聞")
        return news_articles

    def save_news_to_file(self, news_articles: List[Dict], filename: str = "news_data.txt"):
        """將新聞資料儲存到文件"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"新聞爬取報告\n")
                f.write(f"生成時間: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"總計: {len(news_articles)} 篇新聞\n")
                f.write("=" * 80 + "\n\n")

                for i, article in enumerate(news_articles, 1):
                    f.write(f"新聞 #{i}\n")
                    f.write(f"標題: {article.get('title', 'N/A')}\n")
                    f.write(f"URL: {article.get('url', 'N/A')}\n")
                    f.write(f"作者: {article.get('author', 'N/A')}\n")
                    f.write(f"發佈日期: {article.get('publish_date', 'N/A')}\n")
                    f.write(f"標籤: {', '.join(article.get('tags', []))}\n")
                    f.write(f"爬取時間: {article.get('crawl_timestamp', 'N/A')}\n")
                    f.write(f"內容預覽: {article.get('content', '')[:200]}...\n")
                    f.write("-" * 80 + "\n\n")

            self.logger.info(f"新聞資料已儲存到: {filename}")

        except Exception as e:
            self.logger.error(f"儲存新聞資料時發生錯誤: {e}")


async def demo_news_crawling():
    """新聞爬蟲示範"""
    print("📰 新聞網站爬蟲示範")
    print("=" * 50)

    # 設定日誌
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # 創建新聞爬蟲
    news_crawler = NewsCrawler()

    # 示範用的 URL 列表 (使用 httpbin 模擬新聞頁面)
    demo_urls = [
        "https://httpbin.org/html",  # 基本 HTML 頁面
        "https://httpbin.org/json",  # JSON 回應
        "https://httpbin.org/xml",   # XML 回應
    ]

    print(f"準備爬取 {len(demo_urls)} 個示範 URL:")
    for i, url in enumerate(demo_urls, 1):
        print(f"  {i}. {url}")

    print("\n🚀 開始爬取...")

    try:
        # 執行爬取
        news_articles = await news_crawler.crawl_news_urls(demo_urls)

        # 顯示結果
        print(f"\n📊 爬取結果統計:")
        print(f"成功爬取: {len(news_articles)} 篇")

        # 顯示每篇新聞的基本資訊
        for i, article in enumerate(news_articles, 1):
            print(f"\n📄 新聞 #{i}:")
            print(f"  標題: {article.get('title', 'N/A')}")
            print(f"  URL: {article.get('url', 'N/A')}")
            print(f"  內容長度: {len(article.get('content', '')) if article.get('content') else 0} 字符")

        # 儲存到文件
        if news_articles:
            news_crawler.save_news_to_file(news_articles)
            print(f"\n💾 資料已儲存到 news_data.txt")

    except Exception as e:
        print(f"❌ 爬取過程中發生錯誤: {e}")


def real_news_example():
    """真實新聞網站範例 (僅供參考，請確保遵守目標網站的 robots.txt)"""
    print("\n" + "=" * 50)
    print("📰 真實新聞網站爬取範例 (請謹慎使用)")
    print("=" * 50)

    # 真實的新聞網站 URL 範例 (使用前請檢查 robots.txt)
    real_news_urls = [
        # 請在使用前檢查這些網站的 robots.txt
        # "https://example-news-site.com/article1",
        # "https://example-news-site.com/article2",
    ]

    print("⚠️  使用真實新聞網站前請注意:")
    print("1. 檢查目標網站的 robots.txt 文件")
    print("2. 遵守網站的使用條款")
    print("3. 設定適當的延遲時間")
    print("4. 不要對網站造成過大負載")
    print("5. 考慮聯繫網站管理員獲得許可")

    if not real_news_urls:
        print("\n📝 目前沒有配置真實的新聞 URL")
        print("   請在 real_news_urls 列表中添加符合規範的 URL")


async def main():
    """主函數"""
    try:
        await demo_news_crawling()
        real_news_example()

        print("\n" + "=" * 60)
        print("🎉 新聞爬蟲示範完成！")
        print("\n💡 提醒事項:")
        print("• 請始終遵守目標網站的 robots.txt")
        print("• 設定合理的延遲時間避免對網站造成負載")
        print("• 尊重網站的使用條款和版權聲明")
        print("• 考慮使用官方 API 而非爬蟲獲取資料")
        print("=" * 60)

    except KeyboardInterrupt:
        print("\n\n⏸️  用戶中斷執行")
    except Exception as e:
        print(f"\n\n❌ 執行過程中發生錯誤: {e}")


if __name__ == "__main__":
    asyncio.run(main())