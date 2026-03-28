#!/usr/bin/env python3
"""
获取 GitHub Trending 数据
支持多种数据源作为备选
"""

import json
import sys
import subprocess
from datetime import datetime, timedelta

def get_trending_via_search():
    """通过 GitHub Search API 获取最近热门仓库"""
    # 搜索最近7天有大量star增长的仓库
    date_range = f"created:>{(datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')}"
    
    cmd = [
        "curl", "-s",
        f"https://api.github.com/search/repositories?q={date_range}&sort=stars&order=desc&per_page=15"
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        data = json.loads(result.stdout)
        
        items = []
        for item in data.get('items', []):
            items.append({
                "name": item.get('full_name', ''),
                "description": item.get('description', '') or 'No description',
                "stars": item.get('stargazers_count', 0),
                "url": item.get('html_url', ''),
                "language": item.get('language', '') or 'Unknown',
                "source": "github_search"
            })
        return items
    except Exception as e:
        print(f"Warning: GitHub Search API failed: {e}")
        return []


def get_trending_via_cli():
    """尝试通过 gh CLI 获取 trending（如果可用）"""
    # gh CLI 没有直接的 trending 命令，但可以用 search
    cmd = ["gh", "search", "repos", "--limit", "15", "--sort", "stars", 
           "created:>2026-03-21"]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        if result.returncode == 0:
            # 解析 gh 输出（表格格式）
            lines = result.stdout.strip().split('\n')
            items = []
            for line in lines[1:]:  # 跳过表头
                parts = line.split('\t')
                if len(parts) >= 4:
                    items.append({
                        "name": parts[0],
                        "description": parts[1] if len(parts) > 1 else '',
                        "stars": int(parts[2].replace(',', '')) if len(parts) > 2 else 0,
                        "url": f"https://github.com/{parts[0]}",
                        "language": parts[3] if len(parts) > 3 else 'Unknown',
                        "source": "gh_cli"
                    })
            return items
    except Exception as e:
        print(f"Warning: gh CLI failed: {e}")
    return []


def get_trending_via_scrape():
    """通过 curl 直接抓取 trending 页面"""
    cmd = ["curl", "-s", "-L", "https://github.com/trending"]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
        html = result.stdout
        
        # 简单解析 HTML，提取仓库信息
        # 这是一个简化的解析，可能需要根据页面结构调整
        items = []
        
        # 使用正则提取（简化版本）
        import re
        
        # 匹配仓库链接
        repo_pattern = r'<h2[^>]*>.*?<a[^>]*href="/([^"]+)"[^>]*>'
        repos = re.findall(repo_pattern, html, re.DOTALL)
        
        for repo in repos[:15]:
            if repo.startswith('/'):
                repo = repo[1:]
            items.append({
                "name": repo,
                "description": "",
                "stars": 0,
                "url": f"https://github.com/{repo}",
                "language": "",
                "source": "scrape"
            })
        
        return items
    except Exception as e:
        print(f"Warning: Scraping failed: {e}")
        return []


def main():
    """尝试多种方式获取 trending 数据"""
    output = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "time": datetime.now().strftime("%H:%M:%S"),
        "items": [],
        "source_used": ""
    }
    
    # 按优先级尝试不同数据源
    sources = [
        ("GitHub Search API", get_trending_via_search),
        ("Direct Scrape", get_trending_via_scrape),
        ("gh CLI", get_trending_via_cli),
    ]
    
    for source_name, source_func in sources:
        items = source_func()
        if items:
            output["items"] = items
            output["source_used"] = source_name
            print(f"Successfully fetched {len(items)} items via {source_name}")
            break
    
    if not output["items"]:
        output["source_used"] = "failed"
        print("Warning: All sources failed")
    
    print(json.dumps(output, indent=2, ensure_ascii=False))
    return output


if __name__ == "__main__":
    main()