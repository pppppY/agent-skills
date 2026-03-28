# 科技数据源说明

## Hacker News

### API 接口

官方 Firebase API，免费无需认证。

获取热门故事ID：
```
https://hacker-news.firebaseio.com/v0/topstories.json
```

获取故事详情：
```
https://hacker-news.firebaseio.com/v0/item/{id}.json
```

返回字段：
- `title` - 标题
- `score` - 得分（热度指标）
- `url` - 链接（若无则为HN内部链接）
- `by` - 作者
- `time` - 发布时间

### 筛选标准

- `score > 100` 为重点关注
- AI/ML/编程/架构相关优先
- 排除政治、娱乐类话题

## GitHub Trending

### 获取方式

**推荐：使用脚本（多数据源备选）**

```bash
python3 scripts/github_trending.py
```

脚本按优先级尝试：
1. **GitHub Search API** - `https://api.github.com/search/repositories?q=created:>YYYY-MM-DD&sort=stars`
   - 最稳定，无需认证
   - 返回最近创建的热门仓库
   
2. **Direct Scrape** - 直接抓取 `https://github.com/trending`
   - 可能被 GitHub 限制
   
3. **gh CLI** - 使用 `gh search repos` 命令
   - 需要安装 `gh` 并配置认证

**备选：RSS Feed**

- `https://mshibanami.github.io/GitHubTrendingRSS/` (可能不稳定)
- 第三方 trending API

### 关注类别

- AI/ML：机器学习、深度学习、大模型
- 开发者工具：CLI、编辑器、框架
- 数据处理：数据库、数据分析
- 云/DevOps：Kubernetes、Docker、CI/CD

## AI 动态数据源

| 来源 | URL | 特点 |
|------|-----|------|
| VentureBeat AI | https://venturebeat.com/category/ai/ | 业界权威AI新闻 |
| The Verge AI | https://www.theverge.com/ai-artificial-intelligence | 科技媒体AI板块 |
| Hugging Face Blog | https://huggingface.co/blog | ML社区动态 |
| OpenAI Blog | https://openai.com/blog/ | OpenAI官方动态 |
| Anthropic Blog | https://www.anthropic.com/news | Claude相关动态 |

### 搜索关键词

英文：
- `AI news today`
- `artificial intelligence breakthrough`
- `machine learning research`
- `LLM news`

中文：
- `AI 新闻 今日`
- `大模型 动态`
- `人工智能 最新`

## 技术社区补充

| 社区 | 用途 |
|------|------|
| Reddit r/MachineLearning | ML研究讨论 |
| ProductHunt | 新产品发布 |
| Indie Hackers | 创业技术分享 |