#!/usr/bin/env python3
"""
微信公众号数据分析引擎
分析抓取的文章数据，生成统计报告
"""

import json
import os
from datetime import datetime
from collections import Counter
import re

class WeChatAnalytics:
    def __init__(self, data_file):
        self.data_file = data_file
        self.articles = []
        self.stats = {}
        
    def load_data(self):
        """加载数据"""
        if not os.path.exists(self.data_file):
            print(f"数据文件不存在: {self.data_file}")
            return False
            
        with open(self.data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            self.articles = data.get('articles', [])
            
        print(f"已加载 {len(self.articles)} 篇文章")
        return True
    
    def analyze(self):
        """执行分析"""
        if not self.articles:
            return None
            
        # 基础统计
        self.stats = {
            'total_articles': len(self.articles),
            'total_views': 0,
            'total_likes': 0,
            'avg_views': 0,
            'avg_likes': 0,
            'top_articles': [],
            'date_distribution': Counter(),
            'source_distribution': Counter(),
            'title_keywords': [],
        }
        
        # 关键词提取
        all_titles = ' '.join([a.get('title', '') for a in self.articles])
        keywords = self.extract_keywords(all_titles)
        self.stats['title_keywords'] = keywords[:20]
        
        # 时间分布
        for article in self.articles:
            date = article.get('date_text', '')
            if date:
                self.stats['date_distribution'][date] += 1
                
        # 来源分布
        for article in self.articles:
            source = article.get('source', '未知')
            self.stats['source_distribution'][source] += 1
            
        return self.stats
    
    def extract_keywords(self, text):
        """提取关键词"""
        # 简单关键词提取
        words = re.findall(r'[\u4e00-\u9fa5]{2,}', text)
        counter = Counter(words)
        # 过滤常见词
        stopwords = {'的是', '一个', '什么', '怎么', '可以', '一个', '这个', '那个', '就是', '不是'}
        filtered = {k: v for k, v in counter.items() if k not in stopwords and len(k) >= 3}
        return sorted(filtered.items(), key=lambda x: x[1], reverse=True)
    
    def generate_report(self):
        """生成分析报告"""
        if not self.stats:
            return "无数据"
            
        report = f"""
# 📊 公众号数据分析报告

生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## 一、基础数据概览

| 指标 | 数值 |
|------|------|
| 文章总数 | {self.stats['total_articles']} |
| 数据来源 | 搜狗微信搜索 |

---

## 二、高频关键词 (标题)

| 排名 | 关键词 | 出现次数 |
|:----:|--------|:---------:|
"""
        
        for i, (word, count) in enumerate(self.stats['title_keywords'][:10], 1):
            report += f"| {i} | {word} | {count} |\n"
            
        report += """
---

## 三、发布时间分布

| 日期 | 文章数 |
|------|:------:|
"""
        
        for date, count in self.stats['date_distribution'].most_common(10):
            report += f"| {date} | {count} |\n"
            
        report += """
---

## 四、数据来源分布

| 来源 | 文章数 |
|------|:------:|
"""
        
        for source, count in self.stats['source_distribution'].most_common(10):
            report += f"| {source} | {count} |\n"
            
        report += """
---

## 五、优化建议

### 1. 选题方向
根据关键词分析，建议关注以下选题方向：
- 技术深度分析类（OpenClaw、AI Agent、编程工具）
- 实战经验分享类（踩坑经历、效率提升）
- 行业趋势解读类（AI新技术、应用场景）

### 2. 标题优化
- 使用数字（3个、5个、7个）
- 使用情绪词（震惊、终于、揭秘）
- 制造悬念（你不知道的、其实）

### 3. 发布节奏
- 建议每周 3-5 篇
- 早晚高峰（8-9点、12-13点、20-22点）

---

*本报告由 WeChat Analytics 自动生成*
"""
        return report
    
    def export_html(self, output_file):
        """导出HTML可视化大盘"""
        html = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>公众号数据分析大盘</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f5f7fa; padding: 20px; }}
        .container {{ max-width: 1200px; margin: 0 auto; }}
        h1 {{ color: #1a1a1a; margin-bottom: 20px; }}
        .card {{ background: white; border-radius: 12px; padding: 20px; margin-bottom: 20px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }}
        .card h2 {{ color: #333; margin-bottom: 15px; font-size: 18px; }}
        
        .stat-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; }}
        .stat-item {{ text-align: center; padding: 15px; background: #f8f9fa; border-radius: 8px; }}
        .stat-value {{ font-size: 32px; font-weight: bold; color: #1677ff; }}
        .stat-label {{ color: #666; font-size: 14px; margin-top: 5px; }}
        
        table {{ width: 100%; border-collapse: collapse; }}
        th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #eee; }}
        th {{ background: #f8f9fa; font-weight: 600; color: #333; }}
        tr:hover {{ background: #f8f9fa; }}
        
        .keyword-tag {{ display: inline-block; padding: 4px 12px; background: #e6f4ff; color: #1677ff; border-radius: 15px; margin: 3px; font-size: 14px; }}
        
        .chart-placeholder {{ height: 200px; display: flex; align-items: center; justify-content: center; color: #999; }}
        
        .update-time {{ color: #999; font-size: 12px; text-align: right; margin-top: 20px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 公众号数据分析大盘</h1>
        
        <div class="card">
            <h2>📈 核心指标</h2>
            <div class="stat-grid">
                <div class="stat-item">
                    <div class="stat-value">{self.stats['total_articles']}</div>
                    <div class="stat-label">文章总数</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">{len(self.stats['source_distribution'])}</div>
                    <div class="stat-label">数据来源</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">{len(self.stats['date_distribution'])}</div>
                    <div class="stat-label">发布时间跨度</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">{len(self.stats['title_keywords'])}</div>
                    <div class="stat-label">关键词数量</div>
                </div>
            </div>
        </div>
        
        <div class="card">
            <h2>🔑 高频关键词 (标题)</h2>
            <div>
                {"".join([f'<span class="keyword-tag">{k[0]} ({k[1]})</span>' for k in self.stats['title_keywords'][:15]])}
            </div>
        </div>
        
        <div class="card">
            <h2>📅 发布时间分布</h2>
            <table>
                <thead>
                    <tr>
                        <th>日期</th>
                        <th>文章数</th>
                    </tr>
                </thead>
                <tbody>
                    {chr(10).join([f'<tr><td>{d[0]}</td><td>{d[1]}</td></tr>' for d in self.stats['date_distribution'].most_common(10)])}
                </tbody>
            </table>
        </div>
        
        <div class="card">
            <h2>📰 数据来源分布</h2>
            <table>
                <thead>
                    <tr>
                        <th>来源</th>
                        <th>文章数</th>
                    </tr>
                </thead>
                <tbody>
                    {chr(10).join([f'<tr><td>{s[0]}</td><td>{s[1]}</td></tr>' for s in self.stats['source_distribution'].most_common(10)])}
                </tbody>
            </table>
        </div>
        
        <div class="update-time">更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</div>
    </div>
</body>
</html>
"""
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"HTML 大盘已生成: {output_file}")

def main():
    import sys
    data_file = sys.argv[1] if len(sys.argv) > 1 else '../data/articles.json'
    output_dir = os.path.dirname(data_file) or '../data'
    
    analytics = WeChatAnalytics(data_file)
    
    if analytics.load_data():
        analytics.analyze()
        report = analytics.generate_report()
        
        # 保存报告
        report_file = os.path.join(output_dir, 'analysis_report.md')
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"报告已生成: {report_file}")
        
        # 生成 HTML 大盘
        html_file = os.path.join(output_dir, 'dashboard.html')
        analytics.export_html(html_file)
        print(f"大盘已生成: {html_file}")
    else:
        print("数据加载失败")

if __name__ == '__main__':
    main()
