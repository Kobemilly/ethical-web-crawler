#!/usr/bin/env python3
"""
程式碼分析範例

這個範例展示如何使用 CrawlerCodeAnalyzer
分析第三方提供的爬蟲程式碼，評估其合規性
"""

import sys
import os
import logging

# 添加 src 目錄到 Python 路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from ethical_web_crawler import analyze_crawler_code, CrawlerCodeAnalyzer


def setup_logging():
    """設定日誌輸出"""
    logging.basicConfig(
        level=logging.WARNING,  # 只顯示警告以上的日誌
        format='%(levelname)s - %(message)s'
    )


def analyze_bad_crawler():
    """分析有問題的爬蟲程式碼"""
    print("=" * 70)
    print("📋 範例 1: 分析有問題的爬蟲程式碼")
    print("=" * 70)

    bad_crawler_path = "examples/sample_crawlers/bad_crawler.py"

    if not os.path.exists(bad_crawler_path):
        print(f"❌ 找不到檔案: {bad_crawler_path}")
        return

    print(f"🔍 分析檔案: {bad_crawler_path}")
    print()

    # 使用便捷函數分析
    result = analyze_crawler_code(bad_crawler_path, save_report=False)

    # 額外的評論
    print("\n💬 分析師評論:")
    print("這個爬蟲程式碼存在多個嚴重問題：")
    print("• 無延遲爬取可能造成服務器過載")
    print("• 過高的併發數(50)可能被視為攻擊")
    print("• 使用瀏覽器User-Agent可能誤導網站")
    print("• 無限迴圈可能導致程式無法停止")
    print("• 缺乏適當的錯誤處理")

    return result


def analyze_good_crawler():
    """分析較好的爬蟲程式碼"""
    print("\n" + "=" * 70)
    print("📋 範例 2: 分析相對較好的爬蟲程式碼")
    print("=" * 70)

    good_crawler_path = "examples/sample_crawlers/good_crawler.py"

    if not os.path.exists(good_crawler_path):
        print(f"❌ 找不到檔案: {good_crawler_path}")
        return

    print(f"🔍 分析檔案: {good_crawler_path}")
    print()

    # 使用便捷函數分析
    result = analyze_crawler_code(good_crawler_path, save_report=False)

    # 額外的評論
    print("\n💬 分析師評論:")
    print("這個爬蟲程式碼展示了較好的實踐：")
    print("• 有適當的延遲時間(2-4秒)")
    print("• 合理的併發數限制(2)")
    print("• 檢查robots.txt規範")
    print("• 明確的User-Agent識別")
    print("• 完善的錯誤處理和日誌記錄")

    return result


def detailed_analysis_example():
    """詳細分析範例"""
    print("\n" + "=" * 70)
    print("📋 範例 3: 詳細的程式碼分析")
    print("=" * 70)

    # 創建分析器實例
    analyzer = CrawlerCodeAnalyzer()

    bad_crawler_path = "examples/sample_crawlers/bad_crawler.py"

    if not os.path.exists(bad_crawler_path):
        print(f"❌ 找不到檔案: {bad_crawler_path}")
        return

    print("🔬 執行詳細分析...")

    try:
        # 分析程式碼
        result = analyzer.analyze_python_file(bad_crawler_path)

        # 顯示詳細結果
        print(f"\n📁 檔案: {result.file_path}")

        print("\n⚙️ 提取的配置詳情:")
        for key, value in result.extracted_config.items():
            if key == 'delay_range':
                status = "❌ 過短" if value[0] < 1 else "✅ 適當"
                print(f"  • 延遲時間: {value} - {status}")
            elif key == 'max_concurrent':
                status = "❌ 過多" if value > 5 else "✅ 適當"
                print(f"  • 併發數: {value} - {status}")
            elif key == 'user_agent':
                is_browser = 'Mozilla' in value
                status = "❌ 模擬瀏覽器" if is_browser else "✅ 明確識別"
                print(f"  • User-Agent: {value[:50]}... - {status}")
            else:
                print(f"  • {key}: {value}")

        print(f"\n🌐 檢測到的URL數量: {len(result.detected_urls)}")
        for url in result.detected_urls[:3]:
            print(f"  • {url}")

        print(f"\n📚 使用的函式庫: {', '.join(result.libraries_used)}")

        print(f"\n⚠️ 程式碼問題數量: {len(result.code_issues)}")
        for issue in result.code_issues:
            print(f"  • {issue}")

        if result.compliance_report:
            print(f"\n📊 合規性總分: {result.compliance_report.overall_score}/100")

            print("\n🎯 各項分數:")
            print(f"  • 技術合規: {result.compliance_report.technical_compliance['score']}/100")
            print(f"  • 法律合規: {result.compliance_report.legal_compliance['score']}/100")
            print(f"  • 道德合規: {result.compliance_report.ethical_compliance['score']}/100")

    except Exception as e:
        print(f"❌ 分析失敗: {e}")


def compare_crawlers():
    """比較兩個爬蟲的分析結果"""
    print("\n" + "=" * 70)
    print("📋 範例 4: 爬蟲程式碼比較分析")
    print("=" * 70)

    analyzer = CrawlerCodeAnalyzer()

    files_to_analyze = [
        ("有問題的爬蟲", "examples/sample_crawlers/bad_crawler.py"),
        ("相對較好的爬蟲", "examples/sample_crawlers/good_crawler.py")
    ]

    results = []

    for name, file_path in files_to_analyze:
        if os.path.exists(file_path):
            try:
                result = analyzer.analyze_python_file(file_path)
                results.append((name, result))
            except Exception as e:
                print(f"❌ 分析 {name} 失敗: {e}")

    if len(results) >= 2:
        print("\n📊 比較結果:")
        print("-" * 70)
        print(f"{'項目':<15} {'有問題的爬蟲':<20} {'較好的爬蟲':<20}")
        print("-" * 70)

        # 比較配置
        for name, result in results:
            config = result.extracted_config
            if 'delay_range' in config:
                delay = f"{config['delay_range'][0]}-{config['delay_range'][1]}s"
            else:
                delay = "未檢測到"

            concurrent = config.get('max_concurrent', '未檢測到')
            robots = "✅" if config.get('respect_robots_txt', False) else "❌"

            print(f"延遲時間        {delay:<20}")
            print(f"併發數          {concurrent:<20}")
            print(f"robots.txt      {robots:<20}")

            if result.compliance_report:
                score = result.compliance_report.overall_score
                level = result.compliance_report.compliance_level
                print(f"合規分數        {score}/100 ({level})")

            print("-" * 70)


def practical_usage_tips():
    """實用使用技巧"""
    print("\n" + "=" * 70)
    print("💡 實際使用技巧")
    print("=" * 70)

    tips = [
        "1. 收到別人的爬蟲程式碼時，先用這個工具分析",
        "2. 檢查合規性分數，低於60分需要改善",
        "3. 重點關注CRITICAL和HIGH等級的問題",
        "4. 確認是否遵守robots.txt規範",
        "5. 檢查延遲時間是否合理（建議1秒以上）",
        "6. 確認併發數不要超過5個",
        "7. 檢查User-Agent是否明確識別身份",
        "8. 儲存分析報告供後續參考"
    ]

    for tip in tips:
        print(f"  {tip}")


def main():
    """主函數"""
    print("🕷️  爬蟲程式碼分析器使用範例")
    print("分析第三方提供的爬蟲程式碼，評估合規性")
    print("=" * 80)

    # 設定日誌
    setup_logging()

    try:
        # 確保範例檔案存在
        os.makedirs("examples/sample_crawlers", exist_ok=True)

        # 執行各種分析範例
        analyze_bad_crawler()
        analyze_good_crawler()
        detailed_analysis_example()
        compare_crawlers()
        practical_usage_tips()

        print("\n" + "=" * 80)
        print("🎉 程式碼分析範例執行完成！")
        print()
        print("🔧 如何分析您收到的爬蟲程式碼:")
        print("1. 將程式碼檔案儲存到本地")
        print("2. 使用 analyze_crawler_code('檔案路徑') 分析")
        print("3. 查看分析報告和合規性評分")
        print("4. 根據建議改善程式碼")
        print("=" * 80)

    except KeyboardInterrupt:
        print("\n\n⏸️  用戶中斷執行")
    except Exception as e:
        print(f"\n\n❌ 執行過程中發生錯誤: {e}")


if __name__ == "__main__":
    main()