#!/usr/bin/env python3
"""
获取大盘指数实时数据
支持：A股、美股、港股
"""

import json
import sys
from datetime import datetime

try:
    import akshare as ak
except ImportError:
    print("Error: akshare not installed. Run: pip install akshare")
    sys.exit(1)

try:
    import yfinance as yf
except ImportError:
    print("Error: yfinance not installed. Run: pip install yfinance")
    sys.exit(1)


def get_china_indices():
    """获取A股主要指数"""
    indices = {
        "上证指数": "sh000001",
        "深证成指": "sz399001",
        "创业板指": "sz399006",
        "科创50": "sh000688",
    }
    result = []
    for name, code in indices.items():
        try:
            df = ak.stock_zh_index_spot_em(symbol="上证系列指数")
            row = df[df['代码'] == code.split('sh')[1].split('sz')[1]]
            if len(row) > 0:
                result.append({
                    "name": name,
                    "code": code,
                    "price": float(row['最新价'].values[0]),
                    "change_pct": float(row['涨跌幅'].values[0]),
                })
        except Exception as e:
            print(f"Warning: Failed to get {name}: {e}")
    return result


def get_us_indices():
    """获取美股主要指数"""
    indices = {
        "纳斯达克": "^NDX",
        "标普500": "^GSPC",
        "道琼斯": "^DJI",
    }
    result = []
    for name, symbol in indices.items():
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            current = info.get('currentPrice') or info.get('regularMarketPrice')
            prev = info.get('previousClose')
            change_pct = ((current - prev) / prev * 100) if prev and current else 0
            result.append({
                "name": name,
                "symbol": symbol,
                "price": current,
                "change_pct": round(change_pct, 2),
            })
        except Exception as e:
            print(f"Warning: Failed to get {name}: {e}")
    return result


def get_hk_indices():
    """获取港股主要指数"""
    try:
        df = ak.stock_hk_index_spot_em()
        hang_seng = df[df['代码'] == 'HSI']
        if len(hang_seng) > 0:
            return [{
                "name": "恒生指数",
                "code": "HSI",
                "price": float(hang_seng['最新价'].values[0]),
                "change_pct": float(hang_seng['涨跌幅'].values[0]),
            }]
    except Exception as e:
        print(f"Warning: Failed to get HK indices: {e}")
    return []


def main():
    output = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "time": datetime.now().strftime("%H:%M:%S"),
        "china": get_china_indices(),
        "us": get_us_indices(),
        "hk": get_hk_indices(),
    }
    
    print(json.dumps(output, indent=2, ensure_ascii=False))
    return output


if __name__ == "__main__":
    main()