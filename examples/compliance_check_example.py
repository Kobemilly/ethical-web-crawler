#!/usr/bin/env python3
"""
爬蟲合規性檢查範例

這個範例展示如何使用 CrawlerComplianceChecker
檢查爬蟲配置是否符合國際規範和最佳實踐
"""

import sys
import os
import logging

# 添加 src 目錄到 Python 路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from ethical_web_crawler import check_crawler_compliance, CrawlerComplianceChecker


def setup_logging():
    """設定日誌輸出"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )


def example_good_crawler_config():
    """範例 1: 良好的爬蟲配置檢查"""
    print("=" * 60)
    print("範例 1: 良好的爬蟲配置檢查")
    print("=" * 60)

    # 符合規範的爬蟲配置
    good_config = {
        'delay_range': (2, 5),
        'max_concurrent': 3,
        'respect_robots_txt': True,
        'session_timeout': 30,
        'user_agent': 'EthicalBot/1.0 (+https://example.com/bot; research@example.com)'
    }

    target_urls = [
        'https://httpbin.org/html',
        'https://httpbin.org/json',
        'https://example.com/page1'
    ]

    print("🔍 檢查良好配置的爬蟲...")
    print(f"配置: {good_config}")
    print(f"目標 URLs: {target_urls}")
    print()

    # 執行合規性檢查
    report = check_crawler_compliance(good_config, target_urls, save_report=False)

    return report


def example_poor_crawler_config():
    """範例 2: 有問題的爬蟲配置檢查"""
    print("\n" + "=" * 60)
    print("範例 2: 有問題的爬蟲配置檢查")
    print("=" * 60)

    # 不符合規範的爬蟲配置
    poor_config = {
        'delay_range': (0, 0.1),         # 延遲過短
        'max_concurrent': 20,             # 併發過多
        'respect_robots_txt': False,      # 不遵守 robots.txt
        'session_timeout': 5,             # 超時過短
        'user_agent': 'Mozilla/5.0'      # 沒有明確識別
    }

    target_urls = [
        'https://www.google.com/search?q=test',  # 通常被 robots.txt 禁止
        'https://httpbin.org/html',
        'https://example.com/api/data'
    ]

    print("🔍 檢查有問題配置的爬蟲...")
    print(f"配置: {poor_config}")
    print(f"目標 URLs: {target_urls}")
    print()

    # 執行合規性檢查
    report = check_crawler_compliance(poor_config, target_urls, save_report=False)

    return report


def example_detailed_analysis():
    """範例 3: 詳細的合規性分析"""
    print("\n" + "=" * 60)
    print("範例 3: 詳細的合規性分析")
    print("=" * 60)

    # 創建合規性檢查器
    checker = CrawlerComplianceChecker()

    # 中等配置的爬蟲
    medium_config = {
        'delay_range': (1, 2),
        'max_concurrent': 5,
        'respect_robots_txt': True,
        'session_timeout': 20,
        'user_agent': 'DataCollector/1.0'
    }

    target_urls = [
        'https://httpbin.org/html',
        'https://httpbin.org/robots.txt',
        'https://example.com'
    ]

    print("🔍 執行詳細的合規性分析...")

    # 逐步檢查各個方面
    print("\n1. 檢查 robots.txt 合規性...")
    robots_result = checker.check_robots_compliance(medium_config, target_urls)
    print(f"   robots.txt 檢查分數: {robots_result['score']}/100")
    print(f"   已檢查 robots.txt 文件數: {robots_result['robots_files_checked']}")
    print(f"   允許爬取的 URL 數: {len(robots_result['allowed_urls'])}")
    print(f"   被禁止的 URL 數: {len(robots_result['forbidden_urls'])}")

    print("\n2. 檢查技術合規性...")
    tech_result = checker.check_technical_compliance(medium_config)
    print(f"   技術合規分數: {tech_result['score']}/100")
    print(f"   延遲設定: {tech_result['delay_settings']}")
    print(f"   併發設定: {tech_result['concurrency_settings']}")

    print("\n3. 檢查法律合規性...")
    legal_result = checker.check_legal_compliance(target_urls)
    print(f"   法律合規分數: {legal_result['score']}/100")

    print("\n4. 檢查道德合規性...")
    ethical_result = checker.check_ethical_compliance(medium_config, target_urls)
    print(f"   道德合規分數: {ethical_result['score']}/100")

    print("\n5. 生成完整報告...")
    full_report = checker.generate_compliance_report(medium_config, target_urls)

    # 儲存詳細報告
    filename = checker.save_report(full_report)
    print(f"   📄 詳細報告已儲存: {filename}")

    return full_report


def example_compliance_improvement():
    """範例 4: 合規性改善示範"""
    print("\n" + "=" * 60)
    print("範例 4: 合規性改善示範")
    print("=" * 60)

    # 原始配置（有問題）
    original_config = {
        'delay_range': (0.1, 0.5),
        'max_concurrent': 15,
        'respect_robots_txt': False,
        'session_timeout': 8,
        'user_agent': 'Python'
    }

    target_urls = ['https://httpbin.org/html']

    print("🔧 原始配置檢查...")
    original_report = check_crawler_compliance(original_config, target_urls, save_report=False)
    original_score = original_report.overall_score

    print(f"\n📊 原始分數: {original_score}/100")
    print(f"合規等級: {original_report.compliance_level}")

    # 改善後的配置
    improved_config = {
        'delay_range': (2, 4),           # 增加延遲
        'max_concurrent': 3,             # 減少併發
        'respect_robots_txt': True,      # 啟用 robots.txt
        'session_timeout': 30,           # 增加超時
        'user_agent': 'EthicalCrawler/1.0 (+https://example.com/bot; contact@example.com)'  # 明確識別
    }

    print("\n🔧 改善後配置檢查...")
    improved_report = check_crawler_compliance(improved_config, target_urls, save_report=False)
    improved_score = improved_report.overall_score

    print(f"\n📊 改善後分數: {improved_score}/100")
    print(f"合規等級: {improved_report.compliance_level}")
    print(f"改善幅度: +{improved_score - original_score} 分")

    if improved_score > original_score:
        print("✅ 合規性顯著改善！")
    else:
        print("❌ 需要進一步調整配置")


def example_real_world_scenarios():
    """範例 5: 實際應用場景"""
    print("\n" + "=" * 60)
    print("範例 5: 不同應用場景的合規性要求")
    print("=" * 60)

    scenarios = {
        "學術研究": {
            'delay_range': (3, 6),
            'max_concurrent': 2,
            'respect_robots_txt': True,
            'session_timeout': 45,
            'user_agent': 'AcademicResearch/1.0 (+https://university.edu/research; researcher@university.edu)'
        },
        "商業監控": {
            'delay_range': (5, 10),
            'max_concurrent': 1,
            'respect_robots_txt': True,
            'session_timeout': 60,
            'user_agent': 'BusinessMonitor/1.0 (+https://company.com/monitoring; legal@company.com)'
        },
        "新聞聚合": {
            'delay_range': (2, 4),
            'max_concurrent': 3,
            'respect_robots_txt': True,
            'session_timeout': 30,
            'user_agent': 'NewsAggregator/1.0 (+https://newssite.com/about; editor@newssite.com)'
        }
    }

    target_urls = ['https://httpbin.org/html', 'https://example.com']

    for scenario_name, config in scenarios.items():
        print(f"\n📋 場景: {scenario_name}")
        print(f"配置: {config}")

        report = check_crawler_compliance(config, target_urls, save_report=False)

        print(f"合規分數: {report.overall_score}/100 ({report.compliance_level})")

        # 只顯示嚴重問題
        critical_issues = [issue for issue in report.issues if issue.severity == 'critical']
        if critical_issues:
            print(f"⚠️  嚴重問題: {len(critical_issues)} 個")
        else:
            print("✅ 無嚴重問題")

        print("-" * 40)


def main():
    """主函數"""
    print("🕷️  爬蟲合規性檢查器使用範例")
    print("確保您的爬蟲符合國際規範和最佳實踐")
    print("=" * 80)

    # 設定日誌
    setup_logging()

    try:
        # 執行各種範例
        example_good_crawler_config()
        example_poor_crawler_config()
        example_detailed_analysis()
        example_compliance_improvement()
        example_real_world_scenarios()

        print("\n" + "=" * 80)
        print("🎉 所有合規性檢查範例執行完成！")
        print()
        print("💡 重要提醒:")
        print("• 合規性檢查僅提供技術和法律指導，不能替代法律諮詢")
        print("• 請根據實際使用情況調整配置參數")
        print("• 定期檢查目標網站的 robots.txt 和使用條款變更")
        print("• 始終以尊重和負責任的方式使用爬蟲技術")
        print("=" * 80)

    except KeyboardInterrupt:
        print("\n\n⏸️  用戶中斷執行")
    except Exception as e:
        print(f"\n\n❌ 執行過程中發生錯誤: {e}")


if __name__ == "__main__":
    main()