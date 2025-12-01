#!/usr/bin/env python3
"""
範例：有問題的爬蟲程式碼
這個檔案展示了常見的不良爬蟲實踐，僅供分析使用
"""

import requests
import time
from threading import Thread
import concurrent.futures

# 不好的配置
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
delay = 0  # 沒有延遲
max_threads = 50  # 過多併發

# 目標網站
urls = [
    "https://www.google.com/search?q=test",
    "https://httpbin.org/html",
    "https://example.com/api/data",
    "https://news.ycombinator.com/"
]

def fetch_url(url):
    """獲取單個URL"""
    try:
        # 沒有超時設定
        response = requests.get(url, headers={'User-Agent': user_agent})
        return response.text
    except:
        # 空的異常處理
        pass

def crawl_all_urls():
    """爬取所有URL"""
    # 無限迴圈的風險
    while True:
        # 使用線程池但沒有限制
        with concurrent.futures.ThreadPoolExecutor(max_workers=max_threads) as executor:
            futures = [executor.submit(fetch_url, url) for url in urls]

            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    print(f"成功獲取 {len(result)} 字符")

        # 沒有延遲
        time.sleep(delay)

if __name__ == "__main__":
    print("開始爬取...")
    crawl_all_urls()