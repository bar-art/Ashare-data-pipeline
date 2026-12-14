"""更新 .env 里的 Tushare token 和接口地址。输入 token 时屏幕不显示，也不会打印出来。

    .venv/bin/python scripts/set_tushare.py

地址直接回车表示不改。
"""

import getpass
import os
import re
from pathlib import Path

ENV = Path(__file__).resolve().parent.parent / ".env"


def set_line(text: str, key: str, value: str) -> str:
    line = f"{key}={value}"
    pattern = rf"(?m)^{key}=.*$"
    if re.search(pattern, text):
        return re.sub(pattern, lambda _: line, text)
    return text.rstrip("\n") + "\n" + line + "\n"


def main() -> None:
    text = ENV.read_text(encoding="utf-8") if ENV.exists() else ""
    token = getpass.getpass("新的 TUSHARE_TOKEN（输入不显示，回车不改）：").strip()
    url = input("新的 TUSHARE_HTTP_URL（回车不改）：").strip()
    if token:
        text = set_line(text, "TUSHARE_TOKEN", token)
    if url:
        text = set_line(text, "TUSHARE_HTTP_URL", url)
    ENV.write_text(text, encoding="utf-8")
    os.chmod(ENV, 0o600)
    changed = [name for name, value in (("token", token), ("地址", url)) if value]
    print("已更新：" + "、".join(changed) if changed else "没有修改")


if __name__ == "__main__":
    main()
