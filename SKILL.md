---
name: tech-news
description: "科技新闻热搜分析工具。获取科技热搜话题（天行数据API），由 Claude Code 内置智能进行三维评分分析（有趣度10分 + 前沿性50分 + 潜在影响力40分），生成包含原始新闻和上海技术关联分析的 HTML 报告。适用于每日科技资讯、前沿技术追踪、产业机会分析。无需外部 AI API。"
license: MIT
---

# Tech News Hot Search Analysis

## Overview

This skill provides a complete workflow for analyzing trending tech news topics:
1. Fetch hot search rankings from Tianapi (天行数据)
2. Search web for detailed news and background information
3. **Claude Code directly analyzes** each topic with scoring (no external AI API needed)
4. Generate HTML report with visual highlighting by score tier, including original news content

## Configuration

Before running this skill, configure your API settings in `config.json`:

```json
{
  "hot_search_api": "https://apis.tianapi.com/sicprobe/index",
  "hot_search_api_key": "YOUR_TIANAPI_KEY_HERE",
  "max_topics": 10,
  "output_dir": "./output"
}
```

Get your Tianapi key from: https://www.tianapi.com/

## Workflow

### Step 1: Fetch Hot Search Topics

```bash
python scripts/fetch_hot_topics.py
```

Saves results to `output/hot_topics.json`, including original news fields: source, picUrl, ctime, description.

### Step 2: Prepare Analysis Task for Claude

```bash
python scripts/analyze_topics.py --analyze-with-claude
```

Creates `output/pending_analysis.json` with structured task for Claude Code to fill in.

### Step 3: Claude Analyzes (automatic via skill)

Claude Code reads the pending analysis file and fills in analysis for each topic:
- Name, core breakthrough, implementing unit, region
- interesting_score (max 10), frontier_score (max 50), impact_score (max 40), total_score (max 100)
- Detailed technical analysis, tech trivia, application directions, Shanghai connection

### Step 4: Load Claude's Analysis

```bash
python scripts/analyze_topics.py --load-pending
```

Loads the completed analysis from `pending_analysis.json` into `analyzed_topics.json`.

### Step 5: Generate HTML Report

```bash
python scripts/generate_report.py
```

Creates `output/tech_news_report.html` with:
- Original news section (source, time, description, link to original)
- AI analysis with scores
- Visual highlighting by score tier

## Score Tiers

| Tier | Score | Style |
|------|-------|-------|
| 卓越 (Excellent) | ≥ 85 | Gold border |
| 优秀 (Good) | 70–84 | Blue border |
| 良好 (Average) | 50–69 | Green border |
| 普通 (Poor) | < 50 | Gray |

## Dependencies

```bash
pip install requests
```

## License

MIT License - Feel free to modify and extend for your needs.
