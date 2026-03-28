#!/usr/bin/env python3
"""
获取A股行业板块涨跌分析
"""

import json
import sys
import argparse
from datetime import datetime

try:
    import akshare as ak
except ImportError:
    print("Error: akshare not installed. Run: pip install akshare")
    sys.exit(1)


# 重点关注的板块
KEY_SECTORS = [
    "新能源", "半导体", "医药", "白酒", "军工", "地产", "银行",
    "汽车", "光伏", "锂电池", "芯片", "人工智能", "机器人"
]


def get_sector_performance(top_n=10):
    """获取板块涨跌排行"""
    try:
        # 获取板块实时数据
        df = ak.stock_board_industry_name_em()
        
        # 按涨跌幅排序
        df_sorted = df.sort_values(by='涨跌幅', ascending=False)
        
        # 领涨板块
        top_gainers = df_sorted.head(top_n)
        gainers = []
        for _, row in top_gainers.iterrows():
            name = row['板块名称']
            gainers.append({
                "name": name,
                "change_pct": float(row['涨跌幅']),
                "is_key": any(k in name for k in KEY_SECTORS),
            })
        
        # 领跌板块
        top_losers = df_sorted.tail(top_n)
        losers = []
        for _, row in top_losers.iterrows():
            name = row['板块名称']
            losers.append({
                "name": name,
                "change_pct": float(row['涨跌幅']),
                "is_key": any(k in name for k in KEY_SECTORS),
            })
        
        # 重点板块单独提取
        key_sector_data = []
        for _, row in df.iterrows():
            name = row['板块名称']
            if any(k in name for k in KEY_SECTORS):
                key_sector_data.append({
                    "name": name,
                    "change_pct": float(row['涨跌幅']),
                })
        
        return {
            "gainers": gainers,
            "losers": losers,
            "key_sectors": key_sector_data,
        }
        
    except Exception as e:
        print(f"Error: Failed to get sector data: {e}")
        return None


def main():
    parser = argparse.ArgumentParser(description="获取A股板块涨跌分析")
    parser.add_argument("--top", type=int, default=10, help="显示前N个涨跌板块")
    args = parser.parse_args()
    
    output = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "time": datetime.now().strftime("%H:%M:%S"),
    }
    
    sector_data = get_sector_performance(args.top)
    if sector_data:
        output["sectors"] = sector_data
    
    print(json.dumps(output, indent=2, ensure_ascii=False))
    return output


if __name__ == "__main__":
    main()