#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tech News HTML Report Generator

Generates an interactive HTML report from analyzed topics.
Includes original news section with source, time, description, and link.
"""

import json
import os
import sys
from datetime import datetime
from typing import List, Dict, Any

# Fix Windows console encoding
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')


def load_config() -> Dict[str, Any]:
    """Load configuration from config.json."""
    config_path = os.path.join(os.path.dirname(__file__), "..", "config.json")
    default_config = {
        "output_dir": "./output"
    }

    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            config = json.load(f)
            for key, value in default_config.items():
                if key not in config:
                    config[key] = value
            return config
    return default_config


def load_analyzed_topics(input_path: str) -> List[Dict[str, Any]]:
    """Load analyzed topics from JSON file."""
    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        return data.get("topics", [])


def get_score_tier(score: int) -> tuple:
    """Get tier info (label, color_class) for a score."""
    if score >= 85:
        return ("卓越", "excellent")
    elif score >= 70:
        return ("优秀", "good")
    elif score >= 50:
        return ("良好", "average")
    else:
        return ("普通", "poor")


def generate_html(topics: List[Dict[str, Any]]) -> str:
    """Generate HTML report from analyzed topics."""
    # Sort by total score descending
    sorted_topics = sorted(topics, key=lambda x: x.get("total_score", 0), reverse=True)

    # Generate topic cards
    topic_cards = []
    for topic in sorted_topics:
        score = topic.get("total_score", 0)
        interesting = topic.get("interesting_score", 0)
        frontier = topic.get("frontier_score", 0)
        impact = topic.get("impact_score", 0)
        tier_label, tier_class = get_score_tier(score)

        name = topic.get("name", topic.get("original_title", "未知"))
        breakthrough = topic.get("core_breakthrough", "暂无描述")
        unit = topic.get("implementing_unit", "未知")
        region = topic.get("region", "未知")
        analysis = topic.get("analysis", "")
        tech_trivia = topic.get("tech_trivia", "")
        application_directions = topic.get("application_directions", "")
        shanghai_connection = topic.get("shanghai_connection", "")
        tech_tags = topic.get("tech_tags", [])
        related_links = topic.get("related_links", [])

        # Original news fields
        original_title = topic.get("original_title", "")
        original_url = topic.get("original_url", "")
        original_description = topic.get("original_description", "")
        original_source = topic.get("original_source", "")
        original_ctime = topic.get("original_ctime", "")

        # Build original news section
        source_time_parts = []
        if original_source:
            source_time_parts.append(f'<span class="news-source">{original_source}</span>')
        if original_ctime:
            source_time_parts.append(f'<span class="news-time">{original_ctime}</span>')
        source_time = " &nbsp;·&nbsp; ".join(source_time_parts)

        original_news_html = ""
        if original_title or original_description:
            original_news_html = f'''<div class="original-news-section">
                <h3>📰 原始新闻</h3>
                {f'<div class="news-meta">{source_time}</div>' if source_time else ''}
                {f'<p class="original-title"><strong>{original_title}</strong></p>' if original_title else ''}
                {f'<p class="original-description">{original_description}</p>' if original_description else ''}
                {f'<a href="{original_url}" target="_blank" class="read-more">阅读原文 →</a>' if original_url else ''}
            </div>'''

        # Generate tags HTML
        tags_html = " ".join([f'<span class="tag">{tag}</span>' for tag in tech_tags])

        # Generate links HTML
        links_html = ""
        if related_links:
            links_html = "<div class='links'><strong>相关链接:</strong><br>"
            links_html += "<br>".join([f"<a href='{link}' target='_blank'>{link}</a>" for link in related_links if link])
            links_html += "</div>"

        # Generate trivia section
        trivia_html = ""
        if tech_trivia and tech_trivia != "暂无相关信息":
            trivia_html = f'''<div class="trivia-section">
                <h3>💡 技术趣闻</h3>
                <p>{tech_trivia}</p>
            </div>'''

        # Generate applications section
        apps_html = ""
        if application_directions and application_directions != "待分析":
            apps_html = f'''<div class="applications-section">
                <h3>🚀 应用方向</h3>
                <p>{application_directions}</p>
            </div>'''

        # Generate shanghai connection section
        shanghai_html = ""
        if shanghai_connection and shanghai_connection != "待分析":
            if isinstance(shanghai_connection, dict):
                sections = []

                if 'research_teams' in shanghai_connection or 'enterprises' in shanghai_connection:
                    teams = shanghai_connection.get('research_teams', [])
                    companies = shanghai_connection.get('enterprises', [])
                    if teams or companies:
                        team_parts = []
                        if teams:
                            team_parts.append("<strong>科研团队:</strong> " + ", ".join(teams))
                        if companies:
                            team_parts.append("<strong>企业:</strong> " + ", ".join(companies))
                        sections.append("<p>" + "<br>".join(team_parts) + "</p>")

                if 'technology_comparison' in shanghai_connection:
                    tech_comp = shanghai_connection['technology_comparison']
                    if tech_comp:
                        comp_parts = []
                        for key, value in tech_comp.items():
                            if value:
                                key_map = {
                                    'algorithm_architecture': '算法架构',
                                    'chip_process': '芯片制程',
                                    'material_technology': '材料技术',
                                    'system_integration': '系统集成'
                                }
                                label = key_map.get(key, key)
                                comp_parts.append(f"<strong>{label}:</strong> {value}")
                        if comp_parts:
                            sections.append("<p><strong>技术水平对比:</strong><br>" + "<br>".join(comp_parts) + "</p>")

                if 'industry_chain' in shanghai_connection:
                    chain = shanghai_connection['industry_chain']
                    if chain:
                        chain_parts = []
                        for stage in ['upstream', 'midstream', 'downstream']:
                            if stage in chain and chain[stage]:
                                stage_map = {'upstream': '上游', 'midstream': '中游', 'downstream': '下游'}
                                items = chain[stage] if isinstance(chain[stage], list) else [chain[stage]]
                                if items:
                                    chain_parts.append(f"<strong>{stage_map[stage]}:</strong> " + ", ".join(items))
                        if chain_parts:
                            sections.append("<p><strong>产业链基础:</strong><br>" + "<br>".join(chain_parts) + "</p>")

                if 'market_opportunities' in shanghai_connection:
                    opps = shanghai_connection['market_opportunities']
                    if opps:
                        opp_parts = []
                        if 'specific_track' in opps and opps['specific_track']:
                            opp_parts.append("<strong>细分赛道:</strong> " + ", ".join(opps['specific_track']))
                        if 'undertaking_enterprises' in opps and opps['undertaking_enterprises']:
                            opp_parts.append("<strong>承接企业:</strong> " + ", ".join(opps['undertaking_enterprises']))
                        if 'business_models' in opps and opps['business_models']:
                            models = opps['business_models'] if isinstance(opps['business_models'], list) else [opps['business_models']]
                            opp_parts.append("<strong>商业模式:</strong> " + ", ".join(models))
                        if 'time_expectation' in opps and opps['time_expectation']:
                            opp_parts.append("<strong>预期时间:</strong> " + opps['time_expectation'])
                        if opp_parts:
                            sections.append("<p><strong>承接机会:</strong><br>" + "<br>".join(opp_parts) + "</p>")

                if 'industrial_parks' in shanghai_connection:
                    parks = shanghai_connection['industrial_parks']
                    if parks:
                        sections.append("<p><strong>产业园区:</strong> " + ", ".join(parks) + "</p>")

                if not sections:
                    sections.append("<p>" + str(shanghai_connection) + "</p>")

                shanghai_html = '<div class="shanghai-section">\n                <h3>🏙️ 上海关联</h3>\n                ' + "\n                ".join(sections) + '\n            </div>'
            else:
                shanghai_html = '<div class="shanghai-section">\n                <h3>🏙️ 上海关联</h3>\n                <p>' + str(shanghai_connection) + '</p>\n            </div>'

        topic_cards.append(f'''
        <div class="topic-card {tier_class}">
            <div class="card-header">
                <h2 class="title">{name}</h2>
                <div class="score-badge {tier_class}">
                    <span class="score-value">{score}</span>
                    <span class="score-label">/100</span>
                </div>
            </div>
            <div class="tier-badge {tier_class}">{tier_label}</div>

            <div class="card-body">
                {original_news_html}

                <div class="info-grid">
                    <div class="info-item">
                        <span class="label">核心突破:</span>
                        <span class="value">{breakthrough}</span>
                    </div>
                    <div class="info-item">
                        <span class="label">实现单位:</span>
                        <span class="value">{unit}</span>
                    </div>
                    <div class="info-item">
                        <span class="label">所属地区:</span>
                        <span class="value">{region}</span>
                    </div>
                </div>

                <div class="analysis-section">
                    <h3>📊 技术分析</h3>
                    <p>{analysis}</p>
                </div>

                {trivia_html}

                {apps_html}

                <div class="scores-section">
                    <div class="score-bar">
                        <div class="score-label">有趣度: {interesting}/10</div>
                        <div class="bar-container">
                            <div class="bar-fill interesting" style="width: {(interesting/10)*100}%"></div>
                        </div>
                    </div>
                    <div class="score-bar">
                        <div class="score-label">前沿性: {frontier}/50</div>
                        <div class="bar-container">
                            <div class="bar-fill frontier" style="width: {(frontier/50)*100}%"></div>
                        </div>
                    </div>
                    <div class="score-bar">
                        <div class="score-label">潜在影响力: {impact}/40</div>
                        <div class="bar-container">
                            <div class="bar-fill impact" style="width: {(impact/40)*100}%"></div>
                        </div>
                    </div>
                </div>

                {shanghai_html}
                {f'<div class="tags-section">{tags_html}</div>' if tags_html else ''}
                {links_html}
            </div>
        </div>''')

    topics_html = "\n".join(topic_cards)

    # Generate statistics
    total = len(sorted_topics)
    excellent = sum(1 for t in sorted_topics if t.get("total_score", 0) >= 85)
    good = sum(1 for t in sorted_topics if 70 <= t.get("total_score", 0) < 85)
    average = sum(1 for t in sorted_topics if 50 <= t.get("total_score", 0) < 70)
    avg_score = sum(t.get("total_score", 0) for t in sorted_topics) / total if total > 0 else 0

    current_date = datetime.now().strftime("%Y年%m月%d日")

    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>科技新闻热搜分析报告 - {current_date}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB',
                'Microsoft YaHei', 'Helvetica Neue', Helvetica, Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}

        .header {{
            background: white;
            border-radius: 16px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
        }}

        .header h1 {{
            font-size: 28px;
            color: #1a202c;
            margin-bottom: 10px;
        }}

        .header .date {{
            color: #718096;
            font-size: 14px;
        }}

        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin-top: 20px;
        }}

        .stat-card {{
            background: #f7fafc;
            padding: 15px;
            border-radius: 10px;
            text-align: center;
        }}

        .stat-card .value {{
            font-size: 24px;
            font-weight: bold;
            color: #2d3748;
        }}

        .stat-card .label {{
            font-size: 12px;
            color: #718096;
            margin-top: 5px;
        }}

        .topic-card {{
            background: white;
            border-radius: 16px;
            margin-bottom: 20px;
            overflow: hidden;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
            transition: transform 0.2s, box-shadow 0.2s;
        }}

        .topic-card:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
        }}

        .topic-card.excellent {{
            border: 3px solid #f6ad55;
            background: linear-gradient(to right, #fffaf0, #ffffff);
        }}

        .topic-card.good {{
            border: 2px solid #4299e1;
            background: linear-gradient(to right, #ebf8ff, #ffffff);
        }}

        .topic-card.average {{
            border: 1px solid #10b981;
            background: linear-gradient(to right, #ecfdf5, #ffffff);
        }}

        .topic-card.poor {{
            border: 1px solid #718096;
            background: #f7fafc;
        }}

        .card-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px 25px;
            border-bottom: 1px solid #e2e8f0;
        }}

        .card-header .title {{
            font-size: 20px;
            font-weight: 600;
            color: #1a202c;
        }}

        .score-badge {{
            display: flex;
            align-items: baseline;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: bold;
        }}

        .score-badge.excellent {{
            background: linear-gradient(135deg, #f6ad55, #ed8936);
            color: white;
        }}

        .score-badge.good {{
            background: linear-gradient(135deg, #4299e1, #3182ce);
            color: white;
        }}

        .score-badge.average {{
            background: #e2e8f0;
            color: #4a5568;
        }}

        .score-value {{
            font-size: 28px;
        }}

        .score-label {{
            font-size: 14px;
            opacity: 0.9;
        }}

        .tier-badge {{
            position: absolute;
            top: 15px;
            right: 25px;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 12px;
            font-weight: 600;
            text-transform: uppercase;
        }}

        .tier-badge.excellent {{
            background: #f6ad55;
            color: white;
        }}

        .tier-badge.good {{
            background: #4299e1;
            color: white;
        }}

        .tier-badge.average {{
            background: #a0aec0;
            color: white;
        }}

        .tier-badge.poor {{
            background: #718096;
            color: white;
        }}

        .card-body {{
            padding: 25px;
            position: relative;
        }}

        /* Original news section */
        .original-news-section {{
            margin: 0 0 20px 0;
            background: linear-gradient(135deg, #f0f9ff, #e0f2fe);
            padding: 20px;
            border-radius: 12px;
            border-left: 4px solid #0ea5e9;
        }}

        .original-news-section h3 {{
            font-size: 15px;
            color: #0369a1;
            margin-bottom: 10px;
            display: flex;
            align-items: center;
            gap: 6px;
        }}

        .news-meta {{
            font-size: 12px;
            color: #64748b;
            margin-bottom: 8px;
        }}

        .news-source {{
            font-weight: 600;
            color: #0284c7;
        }}

        .news-time {{
            color: #94a3b8;
        }}

        .original-title {{
            font-size: 15px;
            color: #0c4a6e;
            margin-bottom: 8px;
            line-height: 1.5;
        }}

        .original-description {{
            font-size: 13px;
            color: #334155;
            line-height: 1.7;
            margin-bottom: 10px;
        }}

        .read-more {{
            display: inline-block;
            font-size: 13px;
            color: #0284c7;
            text-decoration: none;
            font-weight: 500;
        }}

        .read-more:hover {{
            text-decoration: underline;
        }}

        .info-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 20px;
        }}

        .info-item {{
            background: #f7fafc;
            padding: 12px 15px;
            border-radius: 8px;
        }}

        .info-item .label {{
            font-size: 12px;
            color: #718096;
            display: block;
            margin-bottom: 4px;
        }}

        .info-item .value {{
            font-size: 14px;
            color: #2d3748;
            font-weight: 500;
        }}

        .analysis-section {{
            margin: 20px 0;
        }}

        .analysis-section h3 {{
            font-size: 14px;
            color: #4a5568;
            margin-bottom: 10px;
        }}

        .analysis-section p {{
            line-height: 1.7;
            color: #2d3748;
        }}

        .trivia-section {{
            margin: 20px 0;
            background: linear-gradient(135deg, #fef3c7, #fde68a);
            padding: 20px;
            border-radius: 12px;
            border-left: 4px solid #f59e0b;
        }}

        .trivia-section h3 {{
            font-size: 16px;
            color: #92400e;
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .trivia-section p {{
            line-height: 1.7;
            color: #78350f;
        }}

        .applications-section {{
            margin: 20px 0;
            background: linear-gradient(135deg, #dbeafe, #bfdbfe);
            padding: 20px;
            border-radius: 12px;
            border-left: 4px solid #3b82f6;
        }}

        .applications-section h3 {{
            font-size: 16px;
            color: #1e40af;
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .applications-section p {{
            line-height: 1.7;
            color: #1e3a8a;
        }}

        .shanghai-section {{
            margin: 20px 0;
            background: linear-gradient(135deg, #fce7f3, #fbcfe8);
            padding: 20px;
            border-radius: 12px;
            border-left: 4px solid #db2777;
        }}

        .shanghai-section h3 {{
            font-size: 16px;
            color: #9d174d;
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .shanghai-section p {{
            line-height: 1.8;
            color: #831843;
            margin-bottom: 10px;
        }}

        .shanghai-section p:last-child {{
            margin-bottom: 0;
        }}

        .shanghai-section strong {{
            color: #9d174d;
            font-weight: 600;
        }}

        .scores-section {{
            margin: 20px 0;
        }}

        .score-bar {{
            margin-bottom: 12px;
        }}

        .score-bar .score-label {{
            font-size: 13px;
            color: #4a5568;
            margin-bottom: 6px;
            display: block;
        }}

        .bar-container {{
            height: 8px;
            background: #e2e8f0;
            border-radius: 4px;
            overflow: hidden;
        }}

        .bar-fill {{
            height: 100%;
            border-radius: 4px;
            transition: width 0.5s ease;
        }}

        .bar-fill.interesting {{
            background: linear-gradient(90deg, #f59e0b, #fbbf24);
        }}

        .bar-fill.frontier {{
            background: linear-gradient(90deg, #8b5cf6, #a78bfa);
        }}

        .bar-fill.impact {{
            background: linear-gradient(90deg, #10b981, #34d399);
        }}

        .tags-section {{
            margin-top: 15px;
        }}

        .tag {{
            display: inline-block;
            background: #edf2f7;
            color: #4a5568;
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 12px;
            margin-right: 8px;
            margin-bottom: 8px;
        }}

        .links {{
            margin-top: 15px;
            padding-top: 15px;
            border-top: 1px dashed #e2e8f0;
        }}

        .links strong {{
            font-size: 12px;
            color: #718096;
        }}

        .links a {{
            color: #4299e1;
            text-decoration: none;
            font-size: 13px;
            display: block;
            margin-top: 5px;
        }}

        .links a:hover {{
            text-decoration: underline;
        }}

        .footer {{
            text-align: center;
            padding: 30px;
            color: white;
            font-size: 14px;
            opacity: 0.8;
        }}

        @media (max-width: 768px) {{
            .card-header {{
                flex-direction: column;
                align-items: flex-start;
            }}

            .score-badge {{
                margin-top: 10px;
            }}

            .info-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔬 科技新闻热搜分析报告</h1>
            <p class="date">生成时间: {current_date}</p>
            <div class="stats">
                <div class="stat-card">
                    <div class="value">{total}</div>
                    <div class="label">分析话题</div>
                </div>
                <div class="stat-card">
                    <div class="value" style="color: #ed8936;">{excellent}</div>
                    <div class="label">卓越 (≥85分)</div>
                </div>
                <div class="stat-card">
                    <div class="value" style="color: #4299e1;">{good}</div>
                    <div class="label">优秀 (70-84分)</div>
                </div>
                <div class="stat-card">
                    <div class="value" style="color: #10b981;">{average}</div>
                    <div class="label">良好 (50-69分)</div>
                </div>
                <div class="stat-card">
                    <div class="value">{avg_score:.1f}</div>
                    <div class="label">平均得分</div>
                </div>
            </div>
        </div>

        {topics_html}

        <div class="footer">
            <p>🔬 聚焦前沿科技 | 由 Claude Code 分析生成 | 评分维度: 有趣度(10分) + 前沿性(50分) + 潜在影响力(40分)</p>
        </div>
    </div>
</body>
</html>'''

    return html


def save_html_report(html: str, output_path: str) -> None:
    """Save HTML report to file."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)


def main():
    """Main entry point."""
    print("Generating HTML report...")

    config = load_config()

    # Determine paths
    output_dir = config["output_dir"]
    if not os.path.isabs(output_dir):
        output_dir = os.path.join(os.path.dirname(__file__), "..", output_dir)

    input_path = os.path.join(output_dir, "analyzed_topics.json")
    output_path = os.path.join(output_dir, "tech_news_report.html")

    if not os.path.exists(input_path):
        print(f"Error: analyzed_topics.json not found at {input_path}")
        print("Please run analyze_topics.py --load-pending first.")
        sys.exit(1)

    # Load analyzed topics
    topics = load_analyzed_topics(input_path)
    print(f"Loaded {len(topics)} analyzed topics")

    if not topics:
        print("No topics to generate report for")
        sys.exit(1)

    # Generate HTML
    html = generate_html(topics)
    save_html_report(html, output_path)

    print(f"HTML report generated: {output_path}")
    print(f"File size: {len(html.encode('utf-8')):,} bytes")

    # Summary
    scores = [t.get("total_score", 0) for t in topics]
    print(f"\nReport Summary:")
    print(f"  Total topics: {len(topics)}")
    print(f"  Average score: {sum(scores)/len(scores):.1f}/100")
    print(f"  Highest score: {max(scores)}/100")
    print(f"  Lowest score: {min(scores)}/100")

    # Try to open in browser
    import webbrowser
    try:
        webbrowser.open(f"file:///{os.path.abspath(output_path).replace(os.sep, '/')}")
        print(f"\nReport opened in browser")
    except Exception:
        pass


if __name__ == "__main__":
    main()
