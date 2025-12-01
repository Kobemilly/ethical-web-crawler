#!/usr/bin/env python3
"""
ITHOME AI 新聞爬蟲
完全符合道德規範的實作
"""

import sys
import os
import json
from datetime import datetime
import logging

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from ethical_web_crawler import crawl_url

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def crawl_ithome_ai_news(max_articles=10):
    """爬取 ITHOME AI 新聞"""
    
    print("="*70)
    print("ITHOME AI 新聞爬蟲")
    print("完全符合道德規範：")
    print("  ✅ 檢查 robots.txt")
    print("  ✅ 2-4秒延遲")
    print("  ✅ 明確 User-Agent")
    print("  ✅ 錯誤處理")
    print("="*70)
    
    base_url = "https://www.ithome.com.tw"
    
    # 嘗試多個可能的 URL
    search_urls = [
        f"{base_url}/news",  # 新聞列表
        f"{base_url}",       # 首頁
    ]
    
    articles = []
    
    for search_url in search_urls:
        logger.info(f"嘗試爬取: {search_url}")
        
        result = crawl_url(search_url, respect_robots=True, delay_range=(2, 4))
        
        if result and result.get('soup'):
            soup = result['soup']
            break
    else:
        logger.error("無法爬取任何頁面")
        return []
    
    # 提取文章連結
    links = soup.find_all('a', href=True)
    article_urls = []
    
    for link in links:
        href = link.get('href')
        if href and ('/news/' in href or '/article/' in href):
            if not href.startswith('http'):
                href = base_url + href
            if href not in article_urls:
                article_urls.append(href)
                if len(article_urls) >= max_articles:
                    break
    
    logger.info(f"找到 {len(article_urls)} 篇文章")
    
    # 爬取每篇文章
    for i, url in enumerate(article_urls, 1):
        logger.info(f"爬取文章 {i}/{len(article_urls)}: {url}")
        
        article_result = crawl_url(url, respect_robots=True, delay_range=(2, 4))
        
        if article_result and article_result.get('soup'):
            article_soup = article_result['soup']
            
            # 提取標題
            title = None
            h1 = article_soup.find('h1')
            if h1:
                title = h1.get_text(strip=True)
            
            # 提取日期
            date = None
            time_tag = article_soup.find('time')
            if time_tag:
                date = time_tag.get_text(strip=True)
            
            # 提取內容片段
            content = []
            for p in article_soup.find_all('p')[:3]:
                text = p.get_text(strip=True)
                if text:
                    content.append(text)
            
            article = {
                'title': title or '無標題',
                'url': url,
                'date': date or '未知',
                'summary': ' '.join(content)[:200] if content else '無內容',
                'crawled_at': datetime.now().isoformat()
            }
            
            articles.append(article)
            logger.info(f"  ✓ {title}")
    
    # 儲存結果
    if articles:
        filename = f"ithome_ai_news_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(articles, f, ensure_ascii=False, indent=2)
        logger.info(f"結果已儲存: {filename}")
    
    return articles


def main():
    articles = crawl_ithome_ai_news(max_articles=5)
    
    print(f"\n{'='*70}")
    print(f"爬取完成！共 {len(articles)} 篇文章")
    print(f"{'='*70}\n")
    
    for i, article in enumerate(articles, 1):
        print(f"{i}. {article['title']}")
        print(f"   日期: {article['date']}")
        print(f"   摘要: {article['summary'][:100]}...")
        print()


if __name__ == "__main__":
    main()
