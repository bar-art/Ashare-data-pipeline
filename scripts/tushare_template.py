"""Tushare 连接模板（第三方转发）。

token 和接口地址都从本项目的 .env 读取，代码里不写 token：
    TUSHARE_TOKEN=<卖家给的 token>
    TUSHARE_HTTP_URL=<卖家给的地址，如 http://主机:端口>

换卡时只改 .env 这两行，或运行：
    .venv/bin/python scripts/set_tushare.py
运行本模板：
    .venv/bin/python scripts/tushare_template.py
"""

import tushare as ts

from quant_agent.config import Settings

settings = Settings()
token = settings.tushare_token.get_secret_value()
pro = ts.pro_api(token)
pro._DataApi__token = token  # 第三方转发必须有这一行
if settings.tushare_http_url:
    pro._DataApi__http_url = settings.tushare_http_url

# 查询过期时间
df = pro.token_expire()
print(df)

# 常规接口
d1 = pro.index_basic(limit=5)
print(d1)

# 使用 pro_bar 接口时要加上 api=pro
d2 = ts.pro_bar(api=pro, ts_code="000001.SZ", limit=3)
print(d2)
