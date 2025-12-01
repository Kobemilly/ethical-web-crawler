"""
爬蟲程式碼分析器 - Crawler Code Analyzer

這個模組可以分析現有的爬蟲程式碼，提取配置資訊，
並進行合規性檢查，生成詳細的分析報告。

使用場景：
- 分析第三方提供的爬蟲程式碼
- 評估現有爬蟲的合規性
- 為程式碼審查提供建議
"""

import ast
import re
import os
import json
import logging
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
import importlib.util

from .compliance_checker import CrawlerComplianceChecker, ComplianceReport


@dataclass
class CodeAnalysisResult:
    """程式碼分析結果"""
    file_path: str
    extracted_config: Dict[str, Any]
    detected_urls: List[str]
    code_issues: List[str]
    libraries_used: List[str]
    compliance_report: Optional[ComplianceReport] = None


class CrawlerCodeAnalyzer:
    """
    爬蟲程式碼分析器

    可以分析Python爬蟲程式碼，提取配置資訊，
    檢測潛在問題，並進行合規性評估。
    """

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.compliance_checker = CrawlerComplianceChecker()

    def analyze_python_file(self, file_path: str) -> CodeAnalysisResult:
        """
        分析Python爬蟲檔案

        Args:
            file_path: Python檔案路徑

        Returns:
            CodeAnalysisResult: 分析結果
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"找不到檔案: {file_path}")

        # 讀取程式碼
        with open(file_path, 'r', encoding='utf-8') as f:
            code_content = f.read()

        # 分析程式碼
        extracted_config = self._extract_config_from_code(code_content)
        detected_urls = self._extract_urls_from_code(code_content)
        code_issues = self._analyze_code_issues(code_content)
        libraries_used = self._extract_libraries(code_content)

        # 建立分析結果
        result = CodeAnalysisResult(
            file_path=file_path,
            extracted_config=extracted_config,
            detected_urls=detected_urls,
            code_issues=code_issues,
            libraries_used=libraries_used
        )

        # 如果有足夠的配置資訊，進行合規性檢查
        if extracted_config and detected_urls:
            try:
                result.compliance_report = self.compliance_checker.generate_compliance_report(
                    extracted_config, detected_urls
                )
            except Exception as e:
                self.logger.warning(f"合規性檢查失敗: {e}")

        return result

    def _extract_config_from_code(self, code: str) -> Dict[str, Any]:
        """從程式碼中提取爬蟲配置"""
        config = {}

        try:
            # 解析AST
            tree = ast.parse(code)

            # 尋找變數賦值
            for node in ast.walk(tree):
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            var_name = target.id

                            # 檢查常見的配置變數名稱
                            if any(keyword in var_name.lower() for keyword in [
                                'delay', 'sleep', 'wait', 'interval'
                            ]):
                                value = self._extract_value_from_ast(node.value)
                                if value is not None:
                                    if isinstance(value, (int, float)):
                                        config['delay_range'] = (value, value + 1)
                                    elif isinstance(value, (list, tuple)) and len(value) == 2:
                                        config['delay_range'] = tuple(value)

                            elif any(keyword in var_name.lower() for keyword in [
                                'concurrent', 'thread', 'worker', 'parallel'
                            ]):
                                value = self._extract_value_from_ast(node.value)
                                if isinstance(value, int):
                                    config['max_concurrent'] = value

                            elif 'timeout' in var_name.lower():
                                value = self._extract_value_from_ast(node.value)
                                if isinstance(value, (int, float)):
                                    config['session_timeout'] = value

                            elif 'user_agent' in var_name.lower() or 'useragent' in var_name.lower():
                                value = self._extract_value_from_ast(node.value)
                                if isinstance(value, str):
                                    config['user_agent'] = value

        except Exception as e:
            self.logger.warning(f"AST解析失敗: {e}")

        # 使用正則表達式作為備用方案
        if not config:
            config.update(self._extract_config_with_regex(code))

        # 檢查是否遵守robots.txt
        robots_patterns = [
            r'robots\.txt',
            r'RobotFileParser',
            r'can_fetch',
            r'respect.*robot',
            r'robot.*check'
        ]

        config['respect_robots_txt'] = any(
            re.search(pattern, code, re.IGNORECASE) for pattern in robots_patterns
        )

        return config

    def _extract_config_with_regex(self, code: str) -> Dict[str, Any]:
        """使用正則表達式提取配置（備用方案）"""
        config = {}

        # 延遲相關
        delay_patterns = [
            r'sleep\s*\(\s*([0-9.]+)\s*\)',
            r'delay\s*=\s*([0-9.]+)',
            r'wait\s*=\s*([0-9.]+)',
            r'time\.sleep\s*\(\s*([0-9.]+)\s*\)'
        ]

        for pattern in delay_patterns:
            matches = re.findall(pattern, code)
            if matches:
                delay_val = float(matches[0])
                config['delay_range'] = (delay_val, delay_val + 1)
                break

        # User-Agent
        ua_patterns = [
            r'["\']User-Agent["\']\s*:\s*["\']([^"\']+)["\']',
            r'user_agent\s*=\s*["\']([^"\']+)["\']',
            r'headers\s*=\s*{.*["\']User-Agent["\']\s*:\s*["\']([^"\']+)["\']'
        ]

        for pattern in ua_patterns:
            matches = re.findall(pattern, code, re.IGNORECASE | re.DOTALL)
            if matches:
                config['user_agent'] = matches[0]
                break

        # 併發數
        concurrent_patterns = [
            r'max_workers\s*=\s*([0-9]+)',
            r'pool\s*=\s*Pool\s*\(\s*([0-9]+)\s*\)',
            r'ThreadPoolExecutor\s*\(\s*max_workers\s*=\s*([0-9]+)\s*\)'
        ]

        for pattern in concurrent_patterns:
            matches = re.findall(pattern, code)
            if matches:
                config['max_concurrent'] = int(matches[0])
                break

        return config

    def _extract_value_from_ast(self, node) -> Any:
        """從AST節點提取值"""
        if isinstance(node, ast.Constant):  # Python 3.8+
            return node.value
        elif isinstance(node, ast.Num):  # Python < 3.8
            return node.n
        elif isinstance(node, ast.Str):  # Python < 3.8
            return node.s
        elif isinstance(node, (ast.List, ast.Tuple)):
            return [self._extract_value_from_ast(item) for item in node.elts]
        return None

    def _extract_urls_from_code(self, code: str) -> List[str]:
        """從程式碼中提取URL"""
        urls = []

        # URL 正則表達式
        url_patterns = [
            r'https?://[^\s\'"<>]+',
            r'["\']https?://[^"\']+["\']',
            r'url\s*=\s*["\']([^"\']+)["\']'
        ]

        for pattern in url_patterns:
            matches = re.findall(pattern, code)
            for match in matches:
                # 清理URL
                url = match.strip('\'"')
                if url.startswith('http') and url not in urls:
                    urls.append(url)

        return urls[:10]  # 限制數量避免過多

    def _analyze_code_issues(self, code: str) -> List[str]:
        """分析程式碼問題"""
        issues = []

        # 檢查潛在問題
        checks = [
            {
                'pattern': r'while\s+True\s*:',
                'issue': '發現無限迴圈，可能造成程式無法停止'
            },
            {
                'pattern': r'sleep\s*\(\s*0\s*\)',
                'issue': '發現 sleep(0)，沒有實際延遲效果'
            },
            {
                'pattern': r'requests\.get\([^)]*timeout\s*=\s*None',
                'issue': '發現無超時設定的請求，可能導致程式掛起'
            },
            {
                'pattern': r'except\s*:\s*pass',
                'issue': '發現空的異常處理，可能隱藏重要錯誤'
            },
            {
                'pattern': r'User-Agent.*Mozilla.*Chrome',
                'issue': '使用瀏覽器User-Agent可能誤導網站，建議使用明確的爬蟲識別'
            },
            {
                'pattern': r'range\s*\(\s*[0-9]{3,}\s*\)',
                'issue': '發現大範圍迴圈，可能產生過多請求'
            }
        ]

        for check in checks:
            if re.search(check['pattern'], code, re.IGNORECASE):
                issues.append(check['issue'])

        return issues

    def _extract_libraries(self, code: str) -> List[str]:
        """提取使用的函式庫"""
        libraries = []

        # 匹配 import 語句
        import_patterns = [
            r'^import\s+(\w+)',
            r'^from\s+(\w+)',
            r'import\s+(\w+)\s+as',
            r'from\s+(\w+)\s+import'
        ]

        for line in code.split('\n'):
            line = line.strip()
            for pattern in import_patterns:
                match = re.match(pattern, line)
                if match:
                    lib_name = match.group(1)
                    if lib_name not in libraries:
                        libraries.append(lib_name)

        return libraries

    def generate_analysis_report(self, result: CodeAnalysisResult) -> str:
        """生成分析報告"""
        report = []
        report.append("=" * 60)
        report.append("🔍 爬蟲程式碼分析報告")
        report.append("=" * 60)
        report.append(f"📁 檔案: {result.file_path}")
        report.append("")

        # 提取的配置
        report.append("⚙️ 提取的配置:")
        if result.extracted_config:
            for key, value in result.extracted_config.items():
                report.append(f"  • {key}: {value}")
        else:
            report.append("  • 未能提取到明確的配置資訊")
        report.append("")

        # 檢測到的URL
        report.append("🌐 檢測到的目標URL:")
        if result.detected_urls:
            for url in result.detected_urls:
                report.append(f"  • {url}")
        else:
            report.append("  • 未檢測到明確的目標URL")
        report.append("")

        # 使用的函式庫
        report.append("📚 使用的函式庫:")
        for lib in result.libraries_used:
            report.append(f"  • {lib}")
        report.append("")

        # 程式碼問題
        if result.code_issues:
            report.append("⚠️ 發現的程式碼問題:")
            for issue in result.code_issues:
                report.append(f"  • {issue}")
            report.append("")

        # 合規性報告
        if result.compliance_report:
            report.append("📊 合規性評估:")
            report.append(f"  總分: {result.compliance_report.overall_score}/100")
            report.append(f"  等級: {result.compliance_report.compliance_level}")
            report.append("")

            if result.compliance_report.issues:
                report.append("🚨 合規性問題:")
                for issue in result.compliance_report.issues[:3]:
                    report.append(f"  • {issue.title}")
                    report.append(f"    {issue.description}")
                if len(result.compliance_report.issues) > 3:
                    report.append(f"    ... 還有 {len(result.compliance_report.issues) - 3} 個問題")
        else:
            report.append("📊 合規性評估: 無法進行（配置資訊不足）")

        report.append("")
        report.append("=" * 60)

        return "\n".join(report)

    def save_analysis_report(self, result: CodeAnalysisResult, output_file: str = None) -> str:
        """儲存分析報告"""
        if output_file is None:
            base_name = os.path.splitext(os.path.basename(result.file_path))[0]
            output_file = f"{base_name}_analysis_report.txt"

        report_content = self.generate_analysis_report(result)

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report_content)

        return output_file


# 便捷函數
def analyze_crawler_code(file_path: str, save_report: bool = True) -> CodeAnalysisResult:
    """
    便捷的爬蟲程式碼分析函數

    Args:
        file_path: 要分析的Python檔案路徑
        save_report: 是否儲存分析報告

    Returns:
        CodeAnalysisResult: 分析結果
    """
    analyzer = CrawlerCodeAnalyzer()
    result = analyzer.analyze_python_file(file_path)

    # 顯示報告
    print(analyzer.generate_analysis_report(result))

    # 儲存報告
    if save_report:
        report_file = analyzer.save_analysis_report(result)
        print(f"\n📄 分析報告已儲存到: {report_file}")

    return result