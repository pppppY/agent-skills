---
name: finance-news
description: 收集财经热点资讯，覆盖A股大盘、美股、港股、宏观政策、行业板块。Use when: (1) 用户要求财经资讯、股市快讯、金融热点；(2) 定时任务推送财经日报；(3) 查询大盘指数、行业板块涨跌；(4) 关注央行、财政部政策动态。
---

# Finance News

## Overview

财经资讯采集 skill，支持多市场、多维度数据获取，生成结构化报告。

## Workflow

### 1. 大盘指数获取

用 `scripts/market_indices.py` 获取实时指数：

```bash
python3 scripts/market_indices.py
```

输出：上证指数、深证成指、创业板指、纳斯达克、标普500、恒生指数的当日涨跌。

### 2. 行业板块分析

用 `scripts/sector_analysis.py` 获取板块涨跌排行：

```bash
python3 scripts/sector_analysis.py --top 10
```

重点关注：新能源、半导体、医药、白酒、军工、地产、银行。

### 3. 宏观政策快讯

通过 web_search + web_fetch 获取最新政策：

- 搜索关键词：`央行公告 财政部政策 今日`
- 数据源：新华网财经、央行官网、财政部官网

### 4. 报告生成

整合以上数据，生成 markdown 报告：

```markdown
# 📊 财经日报 | YYYY-MM-DD

## 大盘概览

| 指数 | 最新点位 | 涨跌幅 |
|------|---------|--------|
| 上证指数 | xxx | +x.x% |
| 深证成指 | xxx | -x.x% |
| ... | ... | ... |

## 板块热点

**领涨板块**: 新能源 (+x.x%)、半导体 (+x.x%)
**领跌板块**: 地产 (-x.x%)、银行 (-x.x%)

## 宏观政策

- [政策标题] - 一句话摘要
- [政策标题] - 一句话摘要

## 今日关注

- 重点事件1
- 重点事件2
```

## Output Formats

### 精简版（推送用）

标题 + 涨跌幅 + 3条政策快讯，适合飞书/Telegram推送。

### 详细版（本地保存）

完整报告保存到 `reports/YYYY-MM-DD-finance.md`。

## Scripts

| 脚本 | 用途 | 依赖 |
|------|------|------|
| `scripts/market_indices.py` | 获取大盘指数 | akshare, yfinance |
| `scripts/sector_analysis.py` | 板块涨跌分析 | akshare |

## Data Sources

详见 `references/sources.md`。