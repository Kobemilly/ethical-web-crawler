#!/usr/bin/env python3
"""
範例：相對較好的爬蟲程式碼
這個檔案展示了較好的爬蟲實踐
"""

import requests
import time
import logging
from urllib.robotparser import RobotFileParser
from urllib.parse import urljoin, urlparse
import random

# 配置參數
delay_min = 2
delay_max = 4
max_workers = 2
timeout = 30
user_agent = "EthicalBot/1.0 (+https://example.com/bot; contact@example.com)"

# 目標網站
target_urls = [
    "https://httpbin.org/html",
    "https://httpbin.org/json"
]

# 設定日誌
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def check_robots_txt(url, user_agent='*'):
    """檢查robots.txt是否允許爬取"""
    try:
        parsed_url = urlparse(url)
        base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
        robots_url = urljoin(base_url, '/robots.txt')

        rp = RobotFileParser()
        rp.set_url(robots_url)
        rp.read()

        return rp.can_fetch(user_agent, url)
    except Exception as e:
        logger.warning(f"無法檢查robots.txt: {e}")
        return True  # 預設允許

def fetch_url_safely(url):
    """安全地獲取URL"""
    try:
        # 檢查robots.txt
        if not check_robots_txt(url):
            logger.info(f"robots.txt 禁止爬取: {url}")
            return None

        # 隨機延遲
        delay = random.uniform(delay_min, delay_max)
        time.sleep(delay)

        # 發送請求
        headers = {'User-Agent': user_agent}
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()

        logger.info(f"成功獲取: {url}")
        return response.text

    except requests.exceptions.Timeout:
        logger.error(f"請求超時: {url}")
    except requests.exceptions.RequestException as e:
        logger.error(f"請求失敗: {url} - {e}")
    except Exception as e:
        logger.error(f"未知錯誤: {url} - {e}")

    return None

def crawl_urls():
    """爬取URL列表"""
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