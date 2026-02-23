# Tech News Hot Search Analysis Skill

科技新闻热搜分析工具。每日抓取科技热搜话题，由 **Claude Code 内置智能**进行深度分析与评分，生成包含原始新闻和上海技术关联的 HTML 报告。无需外部 AI API。

## 功能特点

- 从天行数据（Tianapi）实时抓取科技热搜
- 保留原始新闻：来源、发布时间、摘要、原文链接
- Claude Code 直接分析，无需智谱/OpenAI 等外部 AI API
- 三维评分：有趣度(10) + 前沿性(50) + 潜在影响力(40) = 100分
- 美观 HTML 报告，按分数分层高亮显示

## 快速开始

### 1. 安装依赖

```bash
pip install requests
```

### 2. 配置 API Key

编辑 `config.json`，填入你的天行数据 API Key：

```json
{
  "hot_search_api": "https://apis.tianapi.com/sicprobe/index",
  "hot_search_api_key": "YOUR_TIANAPI_KEY_HERE",
  "max_topics": 10,
  "output_dir": "./output"
}
```

天行数据 API Key 获取：https://www.tianapi.com/
（需申请 `sicprobe` 接口权限）

### 3. 运行完整流程

```bash
# Step 1: 获取今日热搜
python scripts/fetch_hot_topics.py

# Step 2: 准备分析任务（生成 pending_analysis.json）
python scripts/analyze_topics.py --analyze-with-claude

# Step 3: 在 Claude Code 中调用此 skill，Claude 自动分析各话题

# Step 4: 加载分析结果
python scripts/analyze_topics.py --load-pending

# Step 5: 生成 HTML 报告
python scripts/generate_report.py
```

## 文件结构

```
tech-news/
├── config.json              # 配置文件（API Key 等）
├── requirements.txt         # Python 依赖（仅 requests）
├── SKILL.md                 # Skill 描述
├── README.md                # 本文件
└── scripts/
    ├── fetch_hot_topics.py  # 抓取热搜话题
    ├── analyze_topics.py    # 准备/加载分析（Claude 模式）
    ├── generate_report.py   # 生成 HTML 报告
    ├── claude_helper.py     # 辅助：展示待分析任务列表
    └── demo.py              # 演示脚本（使用示例数据）
```

## 输出文件

```
output/
├── hot_topics.json          # 原始热搜数据（含 source/picUrl/ctime）
├── pending_analysis.json    # Claude 待填写的分析任务
├── analyzed_topics.json     # Claude 完成的分析结果
└── tech_news_report.html    # 最终 HTML 报告
```

## 评分说明

| 维度 | 满分 | 说明 |
|------|------|------|
| 有趣度 | 10 | 新颖性、吸引力 |
| 前沿性 | 50 | 技术先进程度、突破性 |
| 潜在影响力 | 40 | 应用前景、产业价值 |
| **总分** | **100** | 三项之和 |

| 等级 | 分数 | 样式 |
|------|------|------|
| 卓越 | ≥ 85 | 金色边框 |
| 优秀 | 70–84 | 蓝色边框 |
| 良好 | 50–69 | 绿色边框 |
| 普通 | < 50 | 灰色 |

## 常见问题

**Q: 天行数据 API 返回 code=160？**
A: 需要在天行数据平台申请 `sicprobe`（科技探针）接口权限。

**Q: 抓取到 0 条话题？**
A: 确认 config.json 中的 API URL 为 `https://apis.tianapi.com/sicprobe/index`，并填写了正确的 Key。

**Q: 可以更换新闻源吗？**
A: 可以，修改 `config.json` 中的 `hot_search_api` 和 `hot_search_api_key`，并根据新 API 的响应格式调整 `fetch_hot_topics.py` 中的解析逻辑。

## 许可

MIT License
