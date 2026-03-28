---
name: tech-news
description: 收集科技热点资讯，覆盖Hacker News、GitHub Trending、AI动态。Use when: (1) 用户要求科技资讯、技术热点、今日头条；(2) 定时任务推送科技日报；(3) 查询GitHub热门项目；(4) 关注AI/ML领域动态。
---

# Tech News

## Overview

科技资讯采集 skill，从多个技术社区获取热门内容，生成结构化报告。

## Workflow

### 1. Hacker News 热门故事

直接调用 HN API：

```bash
curl -s "https://hacker-news.firebaseio.com/v0/topstories.json" | jq '.[:10][]' | while read id; do curl -s "https://hacker-news.firebaseio.com/v0/item/${id}.json" | jq -c '{id, title, score, url, by}'; done
```

筛选标准：
- score > 100 为重点关注
- AI/ML/编程/架构相关优先

### 2. GitHub Trending

**推荐方式：使用脚本（多数据源备选）**

```bash
python3 scripts/github_trending.py
```

脚本自动尝试以下数据源（按优先级）：
1. **GitHub Search API** - 搜索最近7天热门仓库（最稳定）
2. **Direct Scrape** - 直接抓取 trending 页面（可能被限）
3. **gh CLI** - 如果已安装 gh 命令行工具

**备选方式：web_fetch（可能失败）**

```
web_fetch https://github.com/trending
```

重点关注：
- AI/ML/开发者工具类别
- stars > 500 为重点项目

### 3. AI 动态

通过 web_fetch 获取 VentureBeat AI：

```
web_fetch https://venturebeat.com/category/ai/ --maxChars 15000
```

或通过 web_search 搜索：

```
web_search "AI news today" --count 5
web_search "artificial intelligence breakthrough March 2026" --count 5
```

### 4. 报告生成

整合以上数据，生成 markdown 报告：

```markdown
# 📰 科技日报 | YYYY-MM-DD

## 🔥 今日热点 (Hacker News)

| # | 标题 | 热度 |
|---|------|------|
| 1 | [标题](链接) | 🔥 xxx pts |

## 🚀 GitHub 热门

| 项目 | 描述 | Stars |
|------|------|-------|
| repo/name | 描述 | xxx⭐ |

## 🤖 AI 动态

- **[标题]** - 一句话摘要

## 💡 趋势洞察

- 趋势1
- 趋势2
```

## Output Formats

### 精简版（推送用）

5条热点 + 5个项目 + 3条AI动态，适合飞书/Telegram推送。

### 详细版（本地保存）

完整报告保存到 `reports/YYYY-MM-DD-tech.md`。

## Scripts

| 脚本 | 用途 | 备注 |
|------|------|------|
| `scripts/github_trending.py` | GitHub热门仓库获取 | 多数据源备选，无依赖 |

## Integration

此 skill 已被热点虾 (researcher agent) 采用，每日定时执行并推送飞书群。

## Data Sources

详见 `references/sources.md`。