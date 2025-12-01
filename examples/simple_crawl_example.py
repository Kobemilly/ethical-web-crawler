#!/usr/bin/env python3
"""
簡單爬蟲使用範例

這個範例展示如何使用 EthicalCrawler 進行基本的網頁爬取
包含 robots.txt 遵守和延遲策略
"""

import asyncio
import logging
import sys
import os

# 添加 src 目錄到 Python 路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from ethical_web_crawler import EthicalCrawler, crawl_url, crawl_urls


def setup_logging():
    """設定日誌輸出"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler('crawler.log', encoding='utf-8')
        ]
    )


def example_single_url():
    """範例 1: 爬取單個 URL"""
    print("=" * 50)
    print("範例 1: 爬取單個 URL")
    print("=" * 50)

    # 使用便捷函數爬取單個 URL
    url = "https://httpbin.org/html"

    print(f"正在爬取: {url}")
    result = crawl_url(url, respect_robots=True, delay_range=(1, 2))

    if result:
        print(f"✅ 成功爬取")
        print(f"標題: {result['title']}")
        print(f"狀態碼: {result['status_code']}")
        print(f"User-Agent: {result['user_agent']}")
        print(f"內容長度: {len(result['content'])} 字符")
        print(f"爬取時間戳: {result['timestamp']}")
    else:
        print("❌ 爬取失敗")


def example_multiple_urls():
    """範例 2: 爬取多個 URL (異步)"""
    print("\n" + "=" * 50)
    print("範例 2: 異步爬取多個 URL")
    print("=" * 50)

    # 測試用的 URL 列表
    urls = [
        "https://httpbin.org/html",
        "https://httpbin.org/json",
        "https://httpbin.org/user-agent",
        "https://httpbin.org/headers",
    ]

    async def crawl_multiple():
        print(f"正在異步爬取 {len(urls)} 個 URL...")
        results = await crawl_urls(urls, respect_robots=True, max_concurrent=3)

        success_count = sum(1 for r in results if r is not None)
        print(f"\n結果統計:")
        print(f"✅ 成功: {success_count}/{len(urls)}")
        print(f"❌ 失敗: {len(urls) - success_count}/{len(urls)}")

        for i, result in enumerate(results):
            if result:
                print(f"\n📄 URL {i+1}: {result['url']}")
                print(f"   狀態碼: {result['status_code']}")
                print(f"   標題: {result['title']}")
                print(f"   User-Agent: {result['user_agent']}")
            else:
                print(f"\n❌ URL {i+1}: {urls[i]} - 爬取失敗")

    # 執行異步爬取
    asyncio.run(crawl_multiple())


def example_custom_crawler():
    """範例 3: 自定義爬蟲配置"""
    print("\n" + "=" * 50)
    print("範例 3: 自定義爬蟲配置")
    print("=" * 50)

    # 創建自定義配置的爬蟲
    crawler = EthicalCrawler(
        delay_range=(0.5, 1.5),  # 較短的延遲範圍
        max_concurrent=3,         # 最多 3 個併發請求
        respect_robots_txt=True,  # 遵守 robots.txt
        session_timeout=15        # 15 秒超時
    )

    # 自定義 User-Agent 列表
    custom_user_agents = [
        "EthicalCrawler/1.0 (+https://example.com/bot)",
        "Mozilla/5.0 (compatible; EthicalBot/1.0; +https://example.com/bot)"
    ]
    crawler.user_agent_list = custom_user_agents

    url = "https://httpbin.org/user-agent"

    print(f"使用自定義配置爬取: {url}")
    result = crawler.crawl_single_url(url)

    if result:
        print(f"✅ 成功爬取")
        print(f"狀態碼: {result['status_code']}")
        print(f"使用的 User-Agent: {result['user_agent']}")

        # 從回應中提取實際發送的 User-Agent
        import json
        try:
            content_json = json.loads(result['content'])
            actual_ua = content_json.get('user-agent', 'N/A')
            print(f"伺服器接收到的 User-Agent: {actual_ua}")
        except:
            pass
    else:
        print("❌ 爬取失敗")


def example_robots_txt_check():
    """範例 4: 測試 robots.txt 遵守功能"""
    print("\n" + "=" * 50)
    print("範例 4: robots.txt 遵守功能測試")
    print("=" * 50)

    crawler = EthicalCrawler(respect_robots_txt=True)

    # 測試一些常見網站的 robots.txt
    test_sites = [
        "https://www.google.com/search?q=test",  # 通常被 robots.txt 禁止
        "https://httpbin.org/robots.txt",        # 測試站點
        "https://httpbin.org/html",              # 通常允許
    ]

    for url in test_sites:
        can_crawl = crawler.can_crawl(url)
        delay = crawler.get_crawl_delay(url)

        print(f"\n🔍 測試 URL: {url}")
        print(f"   是否允許爬取: {'✅ 是' if can_crawl else '❌ 否'}")
        print(f"   建議延遲時間: {delay:.2f} 秒")

        if can_crawl:
            print(f"   📝 可以安全爬取此 URL")
        else:
            print(f"   ⚠️  robots.txt 禁止爬取此 URL")


def main():
    """主函數"""
    print("🕷️  Ethical Web Crawler 使用範例")
    print("符合國際規範的道德爬蟲程式")
    print("=" * 60)

    # 設定日誌
    setup_logging()

    try:
        # 執行所有範例
        example_single_url()
        example_multiple_urls()
        example_custom_crawler()
        example_robots_txt_check()

        print("\n" + "=" * 60)
        print("🎉 所有範例執行完成！")
        print("📋 查看 crawler.log 文件獲得詳細日誌")
        print("=" * 60)

    except KeyboardInterrupt:
        print("\n\n⏸️  用戶中斷執行")
    except Exception as e:
        print(f"\n\n❌ 執行過程中發生錯誤: {e}")


if __name__ == "__main__":
    main()