"""
Ethical Web Crawler - 符合國際規範的爬蟲程式

Features:
- Robots.txt compliance (遵守 robots.txt 規範)
- Respectful crawling with delays (延遲請求)
- User-Agent rotation (User-Agent 輪換)
- Rate limiting (速率限制)
- Concurrent requests handling (併發請求處理)
"""

import asyncio
import time
import logging
from typing import List, Optional, Dict, Any
from urllib.robotparser import RobotFileParser
from urllib.parse import urljoin, urlparse
import aiohttp
import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent


class EthicalCrawler:
    """
    符合國際規範的道德爬蟲類

    Features:
    - 自動檢查並遵守 robots.txt
    - 智慧延遲策略
    - User-Agent 輪換
    - 異常處理和重試機制
    """

    def __init__(
        self,
        delay_range: tuple = (1, 3),
        max_concurrent: int = 5,
        user_agent_list: Optional[List[str]] = None,
        respect_robots_txt: bool = True,
        session_timeout: int = 30
    ):
        """
        初始化爬蟲配置

        Args:
            delay_range: 請求間延遲時間範圍 (秒)
            max_concurrent: 最大併發請求數
            user_agent_list: 自定義 User-Agent 列表
            respect_robots_txt: 是否遵守 robots.txt
            session_timeout: 請求超時時間
        """
        self.delay_range = delay_range
        self.max_concurrent = max_concurrent
        self.respect_robots_txt = respect_robots_txt
        self.session_timeout = session_timeout

        # 初始化 User-Agent 生成器
        try:
            self.ua = UserAgent()
        except Exception:
            # 如果 fake-useragent 失敗，使用預設 User-Agent
            self.ua = None

        self.user_agent_list = user_agent_list or [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
        ]

        # robots.txt 快取
        self._robots_cache: Dict[str, RobotFileParser] = {}

        # 設定日誌
        self.logger = logging.getLogger(__name__)

    def _get_random_user_agent(self) -> str:
        """獲取隨機 User-Agent"""
        try:
            if self.ua:
                return self.ua.random
        except Exception:
            pass

        import random
        return random.choice(self.user_agent_list)

    def _get_robots_parser(self, base_url: str) -> Optional[RobotFileParser]:
        """
        獲取指定網站的 robots.txt 解析器

        Args:
            base_url: 網站基礎 URL

        Returns:
            RobotFileParser 實例或 None
        """
        if not self.respect_robots_txt:
            return None

        # 檢查快取
        if base_url in self._robots_cache:
            return self._robots_cache[base_url]

        try:
            robots_url = urljoin(base_url, '/robots.txt')
            rp = RobotFileParser()
            rp.set_url(robots_url)
            rp.read()

            self._robots_cache[base_url] = rp
            self.logger.info(f"已載入 robots.txt: {robots_url}")
            return rp

        except Exception as e:
            self.logger.warning(f"無法載入 robots.txt from {base_url}: {e}")
            # 存儲空值以避免重複嘗試
            self._robots_cache[base_url] = None
            return None

    def can_crawl(self, url: str, user_agent: str = '*') -> bool:
        """
        檢查是否可以爬取指定 URL

        Args:
            url: 要檢查的 URL
            user_agent: User-Agent 字符串

        Returns:
            True 如果可以爬取，False 否則
        """
        if not self.respect_robots_txt:
            return True

        try:
            parsed_url = urlparse(url)
            base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"

            rp = self._get_robots_parser(base_url)
            if rp is None:
                # 如果無法獲取 robots.txt，預設允許
                return True

            can_fetch = rp.can_fetch(user_agent, url)
            if not can_fetch:
                self.logger.info(f"robots.txt 禁止爬取: {url}")

            return can_fetch

        except Exception as e:
            self.logger.error(f"檢查 robots.txt 時發生錯誤: {e}")
            # 錯誤時預設允許
            return True

    def get_crawl_delay(self, url: str, user_agent: str = '*') -> float:
        """
        獲取 robots.txt 中指定的爬取延遲

        Args:
            url: 目標 URL
            user_agent: User-Agent 字符串

        Returns:
            延遲時間（秒）
        """
        import random

        # 基礎隨機延遲
        base_delay = random.uniform(*self.delay_range)

        if not self.respect_robots_txt:
            return base_delay

        try:
            parsed_url = urlparse(url)
            base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"

            rp = self._get_robots_parser(base_url)
            if rp is None:
                return base_delay

            robots_delay = rp.crawl_delay(user_agent)
            if robots_delay:
                # 使用 robots.txt 指定的延遲，但不少於基礎延遲
                return max(float(robots_delay), base_delay)

        except Exception as e:
            self.logger.error(f"獲取爬取延遲時發生錯誤: {e}")

        return base_delay

    def crawl_single_url(self, url: str, **kwargs) -> Optional[Dict[str, Any]]:
        """
        同步爬取單個 URL

        Args:
            url: 要爬取的 URL
            **kwargs: 額外的 requests 參數

        Returns:
            包含響應數據的字典或 None
        """
        user_agent = self._get_random_user_agent()

        # 檢查是否被 robots.txt 禁止
        if not self.can_crawl(url, user_agent):
            self.logger.warning(f"robots.txt 禁止爬取 URL: {url}")
            return None

        # 獲取延遲時間
        delay = self.get_crawl_delay(url, user_agent)

        # 設定請求標頭
        headers = kwargs.get('headers', {})
        headers.update({
            'User-Agent': user_agent,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'zh-TW,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
        kwargs['headers'] = headers
        kwargs['timeout'] = kwargs.get('timeout', self.session_timeout)

        try:
            self.logger.info(f"正在爬取: {url}")

            # 應用延遲
            if delay > 0:
                self.logger.debug(f"等待 {delay:.2f} 秒...")
                time.sleep(delay)

            response = requests.get(url, **kwargs)
            response.raise_for_status()

            # 解析內容
            soup = BeautifulSoup(response.content, 'html.parser')

            result = {
                'url': url,
                'status_code': response.status_code,
                'headers': dict(response.headers),
                'title': soup.title.string.strip() if soup.title else None,
                'content': response.text,
                'soup': soup,
                'timestamp': time.time(),
                'user_agent': user_agent
            }

            self.logger.info(f"成功爬取: {url} (狀態碼: {response.status_code})")
            return result

        except Exception as e:
            self.logger.error(f"爬取 {url} 時發生錯誤: {e}")
            return None

    async def crawl_multiple_urls(self, urls: List[str], **kwargs) -> List[Optional[Dict[str, Any]]]:
        """
        異步爬取多個 URL

        Args:
            urls: URL 列表
            **kwargs: 額外的 aiohttp 參數

        Returns:
            結果列表，每個元素對應一個 URL 的爬取結果
        """
        semaphore = asyncio.Semaphore(self.max_concurrent)

        async def crawl_single_async(session: aiohttp.ClientSession, url: str) -> Optional[Dict[str, Any]]:
            async with semaphore:
                return await self._crawl_single_url_async(session, url, **kwargs)

        async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=self.session_timeout)) as session:
            tasks = [crawl_single_async(session, url) for url in urls]
            results = await asyncio.gather(*tasks, return_exceptions=True)

            # 處理異常
            processed_results = []
            for i, result in enumerate(results):
                if isinstance(result, Exception):
                    self.logger.error(f"URL {urls[i]} 發生異常: {result}")
                    processed_results.append(None)
                else:
                    processed_results.append(result)

            return processed_results

    async def _crawl_single_url_async(self, session: aiohttp.ClientSession, url: str, **kwargs) -> Optional[Dict[str, Any]]:
        """異步爬取單個 URL 的內部方法"""
        user_agent = self._get_random_user_agent()

        # 檢查 robots.txt（同步操作）
        if not self.can_crawl(url, user_agent):
            self.logger.warning(f"robots.txt 禁止爬取 URL: {url}")
            return None

        # 獲取延遲時間
        delay = self.get_crawl_delay(url, user_agent)

        # 設定請求標頭
        headers = kwargs.get('headers', {})
        headers.update({
            'User-Agent': user_agent,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'zh-TW,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })

        try:
            self.logger.info(f"正在異步爬取: {url}")

            # 應用延遲
            if delay > 0:
                self.logger.debug(f"等待 {delay:.2f} 秒...")
                await asyncio.sleep(delay)

            async with session.get(url, headers=headers, **kwargs) as response:
                response.raise_for_status()
                content = await response.text()

                # 解析內容
                soup = BeautifulSoup(content, 'html.parser')

                result = {
                    'url': url,
                    'status_code': response.status,
                    'headers': dict(response.headers),
                    'title': soup.title.string.strip() if soup.title else None,
                    'content': content,
                    'soup': soup,
                    'timestamp': time.time(),
                    'user_agent': user_agent
                }

                self.logger.info(f"成功異步爬取: {url} (狀態碼: {response.status})")
                return result

        except Exception as e:
            self.logger.error(f"異步爬取 {url} 時發生錯誤: {e}")
            return None


# 便捷函數
def crawl_url(url: str, respect_robots: bool = True, delay_range: tuple = (1, 3)) -> Optional[Dict[str, Any]]:
    """
    便捷的單 URL 爬取函數

    Args:
        url: 要爬取的 URL
        respect_robots: 是否遵守 robots.txt
        delay_range: 延遲時間範圍

    Returns:
        爬取結果字典或 None
    """
    crawler = EthicalCrawler(
        delay_range=delay_range,
        respect_robots_txt=respect_robots
    )
    return crawler.crawl_single_url(url)


async def crawl_urls(urls: List[str], respect_robots: bool = True, max_concurrent: int = 5) -> List[Optional[Dict[str, Any]]]:
    """
    便捷的多 URL 異步爬取函數

    Args:
        urls: URL 列表
        respect_robots: 是否遵守 robots.txt
        max_concurrent: 最大併發數

    Returns:
        爬取結果列表
    """
    crawler = EthicalCrawler(
        max_concurrent=max_concurrent,
        respect_robots_txt=respect_robots
    )
    return await crawler.crawl_multiple_urls(urls)