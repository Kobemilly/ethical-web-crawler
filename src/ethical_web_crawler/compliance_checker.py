"""
爬蟲合規性檢查器 - Crawler Compliance Checker

這個模組提供全面的爬蟲合規性檢查功能，確保爬蟲程式符合：
- 國際技術規範 (robots.txt, HTTP 協議)
- 法律要求 (版權、使用條款)
- 道德實踐 (頻寬使用、伺服器負載)
"""

import time
import asyncio
import logging
import json
import re
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
from urllib.parse import urlparse, urljoin
from urllib.robotparser import RobotFileParser
import requests
from dataclasses import dataclass, asdict
from enum import Enum


class ComplianceLevel(Enum):
    """合規性等級"""
    EXCELLENT = "優秀"      # 90-100分
    GOOD = "良好"          # 75-89分
    ACCEPTABLE = "可接受"   # 60-74分
    POOR = "需要改善"      # 40-59分
    CRITICAL = "嚴重問題"   # 0-39分


@dataclass
class ComplianceIssue:
    """合規性問題"""
    category: str           # 問題類別
    severity: str          # 嚴重程度: critical, high, medium, low
    title: str             # 問題標題
    description: str       # 問題描述
    recommendation: str    # 改善建議
    url: Optional[str] = None  # 相關 URL


@dataclass
class ComplianceReport:
    """合規性報告"""
    timestamp: str
    target_urls: List[str]
    overall_score: int
    compliance_level: str
    summary: str
    technical_compliance: Dict[str, Any]
    legal_compliance: Dict[str, Any]
    ethical_compliance: Dict[str, Any]
    issues: List[ComplianceIssue]
    recommendations: List[str]


class CrawlerComplianceChecker:
    """
    爬蟲合規性檢查器

    Features:
    - robots.txt 合規性檢查
    - 延遲和頻率檢查
    - User-Agent 檢查
    - 法律合規性檢查
    - 道德實踐檢查
    - 詳細報告生成
    """

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.issues: List[ComplianceIssue] = []
        self.scores = {
            'technical': 0,
            'legal': 0,
            'ethical': 0
        }

    def check_robots_compliance(self, crawler_config: Dict, target_urls: List[str]) -> Dict[str, Any]:
        """
        檢查 robots.txt 合規性

        Args:
            crawler_config: 爬蟲配置
            target_urls: 目標 URL 列表

        Returns:
            robots.txt 合規性檢查結果
        """
        results = {
            'respect_robots': crawler_config.get('respect_robots_txt', False),
            'robots_files_checked': 0,
            'forbidden_urls': [],
            'allowed_urls': [],
            'crawl_delays': {},
            'score': 0
        }

        if not results['respect_robots']:
            self.issues.append(ComplianceIssue(
                category="技術合規",
                severity="critical",
                title="未啟用 robots.txt 檢查",
                description="爬蟲配置中 respect_robots_txt 設為 False",
                recommendation="立即啟用 respect_robots_txt=True 以遵守網站規範"
            ))
            results['score'] = 0
            return results

        # 檢查每個目標 URL 的 robots.txt
        unique_domains = set()
        for url in target_urls:
            domain = f"{urlparse(url).scheme}://{urlparse(url).netloc}"
            unique_domains.add(domain)

        for domain in unique_domains:
            try:
                robots_url = urljoin(domain, '/robots.txt')
                rp = RobotFileParser()
                rp.set_url(robots_url)
                rp.read()
                results['robots_files_checked'] += 1

                # 檢查目標 URL 的許可狀態
                for url in target_urls:
                    if url.startswith(domain):
                        user_agent = crawler_config.get('user_agent', '*')
                        can_crawl = rp.can_fetch(user_agent, url)

                        if can_crawl:
                            results['allowed_urls'].append(url)
                        else:
                            results['forbidden_urls'].append(url)
                            self.issues.append(ComplianceIssue(
                                category="技術合規",
                                severity="high",
                                title=f"robots.txt 禁止爬取",
                                description=f"URL {url} 被 robots.txt 禁止爬取",
                                recommendation="從爬取列表中移除此 URL 或聯繫網站管理員獲得許可",
                                url=url
                            ))

                        # 檢查爬取延遲
                        crawl_delay = rp.crawl_delay(user_agent)
                        if crawl_delay:
                            results['crawl_delays'][domain] = crawl_delay

            except Exception as e:
                self.logger.warning(f"無法檢查 {domain} 的 robots.txt: {e}")

        # 計算分數
        total_urls = len(target_urls)
        forbidden_count = len(results['forbidden_urls'])

        if total_urls > 0:
            compliance_rate = (total_urls - forbidden_count) / total_urls
            results['score'] = int(compliance_rate * 100)
        else:
            results['score'] = 100

        return results

    def check_technical_compliance(self, crawler_config: Dict) -> Dict[str, Any]:
        """檢查技術合規性"""
        results = {
            'delay_settings': {},
            'concurrency_settings': {},
            'user_agent_settings': {},
            'timeout_settings': {},
            'score': 0
        }

        score = 0
        max_score = 100

        # 檢查延遲設定 (30分)
        delay_range = crawler_config.get('delay_range', (0, 0))
        min_delay, max_delay = delay_range

        results['delay_settings'] = {
            'min_delay': min_delay,
            'max_delay': max_delay,
            'average_delay': (min_delay + max_delay) / 2
        }

        if min_delay >= 1:
            score += 30
            results['delay_settings']['status'] = 'compliant'
        elif min_delay >= 0.5:
            score += 20
            results['delay_settings']['status'] = 'acceptable'
            self.issues.append(ComplianceIssue(
                category="技術合規",
                severity="medium",
                title="延遲時間偏短",
                description=f"最小延遲 {min_delay}s 可能對服務器造成較大負載",
                recommendation="建議將最小延遲增加到 1 秒以上"
            ))
        else:
            results['delay_settings']['status'] = 'non_compliant'
            self.issues.append(ComplianceIssue(
                category="技術合規",
                severity="high",
                title="延遲時間過短",
                description=f"最小延遲 {min_delay}s 可能對服務器造成過大負載",
                recommendation="立即增加延遲時間到 1-3 秒範圍"
            ))

        # 檢查併發設定 (25分)
        max_concurrent = crawler_config.get('max_concurrent', 10)
        results['concurrency_settings'] = {
            'max_concurrent': max_concurrent
        }

        if max_concurrent <= 5:
            score += 25
            results['concurrency_settings']['status'] = 'compliant'
        elif max_concurrent <= 10:
            score += 15
            results['concurrency_settings']['status'] = 'acceptable'
            self.issues.append(ComplianceIssue(
                category="技術合規",
                severity="medium",
                title="併發數偏高",
                description=f"併發數 {max_concurrent} 可能對服務器造成負載",
                recommendation="建議將併發數降低到 5 以下"
            ))
        else:
            results['concurrency_settings']['status'] = 'non_compliant'
            self.issues.append(ComplianceIssue(
                category="技術合規",
                severity="high",
                title="併發數過高",
                description=f"併發數 {max_concurrent} 可能對服務器造成過大負載",
                recommendation="立即將併發數降低到 5 以下"
            ))

        # 檢查 User-Agent 設定 (25分)
        user_agent = crawler_config.get('user_agent', '')
        results['user_agent_settings'] = {
            'user_agent': user_agent,
            'has_contact_info': bool(re.search(r'[+@]', user_agent)),
            'identifies_as_bot': 'bot' in user_agent.lower() or 'crawler' in user_agent.lower()
        }

        if user_agent and len(user_agent) > 10:
            score += 15
            if results['user_agent_settings']['has_contact_info']:
                score += 5
                results['user_agent_settings']['status'] = 'excellent'
            elif results['user_agent_settings']['identifies_as_bot']:
                score += 3
                results['user_agent_settings']['status'] = 'good'
            else:
                results['user_agent_settings']['status'] = 'acceptable'
        else:
            results['user_agent_settings']['status'] = 'non_compliant'
            self.issues.append(ComplianceIssue(
                category="技術合規",
                severity="medium",
                title="User-Agent 設定不當",
                description="缺少清楚的 User-Agent 識別",
                recommendation="使用明確的 User-Agent，包含聯繫資訊或識別為爬蟲"
            ))

        # 檢查超時設定 (20分)
        timeout = crawler_config.get('session_timeout', 10)
        results['timeout_settings'] = {
            'timeout': timeout
        }

        if 15 <= timeout <= 60:
            score += 20
            results['timeout_settings']['status'] = 'compliant'
        elif 10 <= timeout < 15 or 60 < timeout <= 120:
            score += 15
            results['timeout_settings']['status'] = 'acceptable'
        else:
            score += 5
            results['timeout_settings']['status'] = 'non_compliant'
            if timeout < 10:
                self.issues.append(ComplianceIssue(
                    category="技術合規",
                    severity="low",
                    title="超時時間過短",
                    description=f"超時時間 {timeout}s 可能導致請求過於頻繁失敗",
                    recommendation="建議將超時時間設定為 15-60 秒"
                ))

        results['score'] = score
        return results

    def check_legal_compliance(self, target_urls: List[str]) -> Dict[str, Any]:
        """檢查法律合規性"""
        results = {
            'terms_of_service_check': {},
            'copyright_check': {},
            'privacy_policy_check': {},
            'score': 0
        }

        score = 0
        max_score = 100

        # 檢查每個域名的法律頁面
        unique_domains = set()
        for url in target_urls:
            domain = f"{urlparse(url).scheme}://{urlparse(url).netloc}"
            unique_domains.add(domain)

        for domain in unique_domains:
            domain_score = 0

            # 檢查使用條款 (40分)
            tos_urls = [
                urljoin(domain, '/terms'),
                urljoin(domain, '/terms-of-service'),
                urljoin(domain, '/tos'),
                urljoin(domain, '/legal/terms')
            ]

            tos_found = False
            for tos_url in tos_urls:
                try:
                    response = requests.get(tos_url, timeout=10)
                    if response.status_code == 200:
                        tos_found = True
                        results['terms_of_service_check'][domain] = {
                            'found': True,
                            'url': tos_url,
                            'status': 'found'
                        }
                        domain_score += 40
                        break
                except:
                    continue

            if not tos_found:
                results['terms_of_service_check'][domain] = {
                    'found': False,
                    'status': 'not_found'
                }
                self.issues.append(ComplianceIssue(
                    category="法律合規",
                    severity="high",
                    title=f"找不到使用條款 - {domain}",
                    description="無法找到網站的使用條款頁面",
                    recommendation="手動檢查網站使用條款，確保爬取行為符合網站規定",
                    url=domain
                ))

            # 檢查版權聲明 (30分)
            try:
                response = requests.get(domain, timeout=10)
                if response.status_code == 200:
                    content = response.text.lower()
                    copyright_found = 'copyright' in content or '©' in content or '版權' in content

                    results['copyright_check'][domain] = {
                        'found': copyright_found,
                        'status': 'found' if copyright_found else 'not_found'
                    }

                    if copyright_found:
                        domain_score += 30
                    else:
                        self.issues.append(ComplianceIssue(
                            category="法律合規",
                            severity="medium",
                            title=f"版權聲明檢查 - {domain}",
                            description="網站可能包含受版權保護的內容",
                            recommendation="確保爬取和使用的資料符合版權法要求",
                            url=domain
                        ))
            except:
                results['copyright_check'][domain] = {
                    'found': False,
                    'status': 'check_failed'
                }

            # 檢查隱私政策 (30分)
            privacy_urls = [
                urljoin(domain, '/privacy'),
                urljoin(domain, '/privacy-policy'),
                urljoin(domain, '/legal/privacy')
            ]

            privacy_found = False
            for privacy_url in privacy_urls:
                try:
                    response = requests.get(privacy_url, timeout=10)
                    if response.status_code == 200:
                        privacy_found = True
                        results['privacy_policy_check'][domain] = {
                            'found': True,
                            'url': privacy_url,
                            'status': 'found'
                        }
                        domain_score += 30
                        break
                except:
                    continue

            if not privacy_found:
                results['privacy_policy_check'][domain] = {
                    'found': False,
                    'status': 'not_found'
                }

            score += domain_score

        # 計算平均分數
        if len(unique_domains) > 0:
            score = score // len(unique_domains)

        results['score'] = min(score, 100)
        return results

    def check_ethical_compliance(self, crawler_config: Dict, target_urls: List[str]) -> Dict[str, Any]:
        """檢查道德合規性"""
        results = {
            'purpose_clarity': {},
            'data_usage': {},
            'server_respect': {},
            'transparency': {},
            'score': 0
        }

        score = 100  # 從滿分開始，發現問題就扣分

        # 檢查爬取目的明確性 (25分)
        user_agent = crawler_config.get('user_agent', '')
        has_purpose = any(keyword in user_agent.lower() for keyword in [
            'research', 'academic', 'monitoring', 'analysis', 'study'
        ])

        results['purpose_clarity'] = {
            'has_clear_purpose': has_purpose,
            'user_agent': user_agent
        }

        if not has_purpose:
            score -= 15
            self.issues.append(ComplianceIssue(
                category="道德合規",
                severity="medium",
                title="爬取目的不明確",
                description="User-Agent 中沒有說明爬取目的",
                recommendation="在 User-Agent 中說明爬取目的，如研究、監控、分析等"
            ))

        # 檢查服務器尊重 (35分)
        delay_range = crawler_config.get('delay_range', (0, 0))
        max_concurrent = crawler_config.get('max_concurrent', 10)

        server_respect_score = 35

        if delay_range[0] < 1:
            server_respect_score -= 15
        if max_concurrent > 5:
            server_respect_score -= 10
        if not crawler_config.get('respect_robots_txt', False):
            server_respect_score -= 10

        results['server_respect'] = {
            'score': server_respect_score,
            'delay_appropriate': delay_range[0] >= 1,
            'concurrency_appropriate': max_concurrent <= 5,
            'respects_robots': crawler_config.get('respect_robots_txt', False)
        }

        score = min(score, server_respect_score + 65)

        # 檢查透明度 (25分)
        has_contact = '@' in user_agent or '+' in user_agent or 'http' in user_agent
        identifies_as_bot = 'bot' in user_agent.lower() or 'crawler' in user_agent.lower()

        transparency_score = 0
        if has_contact:
            transparency_score += 15
        if identifies_as_bot:
            transparency_score += 10

        results['transparency'] = {
            'score': transparency_score,
            'has_contact_info': has_contact,
            'identifies_as_bot': identifies_as_bot
        }

        if transparency_score < 15:
            self.issues.append(ComplianceIssue(
                category="道德合規",
                severity="medium",
                title="透明度不足",
                description="缺少聯繫資訊或明確的爬蟲身份識別",
                recommendation="在 User-Agent 中添加聯繫方式和明確的爬蟲識別"
            ))

        # 檢查資料使用合理性 (15分)
        data_usage_score = 15  # 預設給分，因為難以自動檢測

        results['data_usage'] = {
            'score': data_usage_score,
            'note': '需要手動確認資料使用是否合理和合法'
        }

        self.issues.append(ComplianceIssue(
            category="道德合規",
            severity="low",
            title="資料使用確認",
            description="請確認爬取的資料使用方式符合法律和道德要求",
            recommendation="確保資料使用僅限於聲明的目的，不用於商業獲利或侵權行為"
        ))

        final_score = min(score, transparency_score + server_respect_score + 25 + 15)
        results['score'] = max(0, final_score)

        return results

    def generate_compliance_report(self, crawler_config: Dict, target_urls: List[str]) -> ComplianceReport:
        """生成完整的合規性報告"""
        self.issues.clear()  # 清空之前的問題

        # 執行各項檢查
        robots_compliance = self.check_robots_compliance(crawler_config, target_urls)
        technical_compliance = self.check_technical_compliance(crawler_config)
        legal_compliance = self.check_legal_compliance(target_urls)
        ethical_compliance = self.check_ethical_compliance(crawler_config, target_urls)

        # 計算總分
        self.scores['technical'] = technical_compliance['score']
        self.scores['legal'] = legal_compliance['score']
        self.scores['ethical'] = ethical_compliance['score']

        # 權重分配: 技術 40%, 法律 30%, 道德 30%
        overall_score = int(
            self.scores['technical'] * 0.4 +
            self.scores['legal'] * 0.3 +
            self.scores['ethical'] * 0.3
        )

        # 確定合規等級
        if overall_score >= 90:
            compliance_level = ComplianceLevel.EXCELLENT
        elif overall_score >= 75:
            compliance_level = ComplianceLevel.GOOD
        elif overall_score >= 60:
            compliance_level = ComplianceLevel.ACCEPTABLE
        elif overall_score >= 40:
            compliance_level = ComplianceLevel.POOR
        else:
            compliance_level = ComplianceLevel.CRITICAL

        # 生成摘要
        critical_issues = len([i for i in self.issues if i.severity == 'critical'])
        high_issues = len([i for i in self.issues if i.severity == 'high'])

        if critical_issues > 0:
            summary = f"發現 {critical_issues} 個嚴重問題，需要立即修正"
        elif high_issues > 0:
            summary = f"發現 {high_issues} 個高優先級問題，建議儘快修正"
        elif overall_score >= 90:
            summary = "爬蟲配置符合所有主要合規要求，表現優秀"
        else:
            summary = "爬蟲配置基本合規，但仍有改善空間"

        # 生成建議
        recommendations = []
        if self.scores['technical'] < 80:
            recommendations.append("調整技術參數：增加延遲時間、減少併發數、完善User-Agent")
        if self.scores['legal'] < 80:
            recommendations.append("加強法律合規：檢查目標網站使用條款和版權政策")
        if self.scores['ethical'] < 80:
            recommendations.append("提升道德實踐：明確爬取目的、增加透明度、尊重服務器資源")

        if not recommendations:
            recommendations.append("維持當前良好的合規實踐")

        return ComplianceReport(
            timestamp=datetime.now().isoformat(),
            target_urls=target_urls,
            overall_score=overall_score,
            compliance_level=compliance_level.value,
            summary=summary,
            technical_compliance={
                **technical_compliance,
                'robots_compliance': robots_compliance
            },
            legal_compliance=legal_compliance,
            ethical_compliance=ethical_compliance,
            issues=self.issues,
            recommendations=recommendations
        )

    def save_report(self, report: ComplianceReport, filename: str = None) -> str:
        """儲存合規性報告到文件"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"compliance_report_{timestamp}.json"

        # 轉換為可序列化的格式
        report_data = asdict(report)

        # 處理 ComplianceIssue 物件
        report_data['issues'] = [asdict(issue) for issue in report.issues]

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, ensure_ascii=False, indent=2)

        return filename

    def print_report_summary(self, report: ComplianceReport):
        """列印報告摘要"""
        print("=" * 60)
        print("🔍 爬蟲合規性檢查報告")
        print("=" * 60)
        print(f"檢查時間: {report.timestamp}")
        print(f"目標 URL 數量: {len(report.target_urls)}")
        print(f"總體評分: {report.overall_score}/100")
        print(f"合規等級: {report.compliance_level}")
        print(f"摘要: {report.summary}")
        print()

        print("📊 各項評分:")
        print(f"  技術合規: {report.technical_compliance['score']}/100")
        print(f"  法律合規: {report.legal_compliance['score']}/100")
        print(f"  道德合規: {report.ethical_compliance['score']}/100")
        print()

        if report.issues:
            print(f"⚠️  發現問題 ({len(report.issues)} 個):")
            for i, issue in enumerate(report.issues[:5], 1):  # 只顯示前5個
                print(f"  {i}. [{issue.severity.upper()}] {issue.title}")
                print(f"     {issue.description}")

            if len(report.issues) > 5:
                print(f"     ... 還有 {len(report.issues) - 5} 個問題 (詳見完整報告)")
            print()

        print("💡 改善建議:")
        for i, rec in enumerate(report.recommendations, 1):
            print(f"  {i}. {rec}")
        print()
        print("=" * 60)


# 便捷函數
def check_crawler_compliance(crawler_config: Dict, target_urls: List[str], save_report: bool = True) -> ComplianceReport:
    """
    便捷的爬蟲合規性檢查函數

    Args:
        crawler_config: 爬蟲配置字典
        target_urls: 目標 URL 列表
        save_report: 是否儲存報告到文件

    Returns:
        ComplianceReport: 合規性報告
    """
    checker = CrawlerComplianceChecker()
    report = checker.generate_compliance_report(crawler_config, target_urls)

    if save_report:
        filename = checker.save_report(report)
        print(f"📄 報告已儲存到: {filename}")

    checker.print_report_summary(report)
    return report