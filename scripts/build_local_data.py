#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 versions.json 复制成可用 <script> 引入的本地副本 versions.local.js。

浏览器在 file:// 下会拦截 fetch 本地 JSON（Origin: null），双击打开 index.html 时
页面会退回到这个副本；通过 http(s) 打开时仍然实时读取 versions.json。

用法：python scripts/build_local_data.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "versions.json"
OUT = ROOT / "versions.local.js"


def main() -> None:
    data = json.loads(SRC.read_text(encoding="utf-8"))
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    OUT.write_text(
        "// 由 scripts/build_local_data.py 从 versions.json 生成，勿手工编辑\n"
        f"window.VERSIONS_DATA = {payload};\n",
        encoding="utf-8",
    )
    print(f"{OUT.name}: {len(data.get('entries', []))} 条, {OUT.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
