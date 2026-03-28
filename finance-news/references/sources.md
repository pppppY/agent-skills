# 财经数据源说明

## A股数据源

### akshare 库

Python 库，免费获取 A股、港股、期货数据。

安装：
```bash
pip install akshare
```

常用接口：
- `ak.stock_zh_index_spot_em()` - A股指数实时行情
- `ak.stock_board_industry_name_em()` - 行业板块涨跌
- `ak.stock_hk_index_spot_em()` - 港股指数行情

官方文档：https://akshare.akfamily.xyz/

## 美股数据源

### yfinance 库

Python 库，获取 Yahoo Finance 数据。

安装：
```bash
pip install yfinance
```

常用符号：
- `^GSPC` - 标普500
- `^NDX` - 纳斯达克100
- `^DJI` - 道琼斯

官方文档：https://github.com ran/yfinance

## 宏观政策数据源

### 推荐网站

| 来源 | URL | 内容 |
|------|-----|------|
| 新华网财经 | http://www.xinhuanet.com/finance/ | 国内财经政策 |
| 央行官网 | http://www.pbc.gov.cn/ | 货币政策公告 |
| 财政部官网 | http://www.mof.gov.cn/ | 财政政策公告 |
| 证券时报 | http://www.stcn.com/ | 股市政策解读 |

### 获取方式

使用 web_search + web_fetch：

```python
web_search("央行公告 今日 货币政策")
web_fetch("http://www.pbc.gov.cn/")
```

## 重点行业板块关键词

- 新能源：光伏、锂电池、风电、储能
- 半导体：芯片、集成电路、光刻
- 医药：生物制药、中药、医疗器械
- 白酒：茅台、五粮液
- 军工：航空航天、国防
- 地产：房地产开发
- 银行：商业银行、金融
- 汽车：新能源汽车、智能驾驶
- 人工智能：AI、机器学习、大模型
- 机器人：工业机器人、服务机器人