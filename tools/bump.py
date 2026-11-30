#!/usr/bin/env python3
"""index.html を直接編集したあとに実行する。バージョン番号を1つ上げ、
index.html の表示（バージョン vNNN（日時 更新））・var CUR=NNN と version.json をそろえる。
使い方: python3 tools/bump.py"""
import re, json, datetime, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
idx = root / "index.html"; ver = root / "version.json"
n = json.loads(ver.read_text())["n"] + 1
jst = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime("%Y/%m/%d %H:%M")
s = idx.read_text(encoding="utf-8")
s, a = re.subn(r"バージョン v\d+（[^）]*更新）", f"バージョン v{n}（{jst} 更新）", s)
s, b = re.subn(r"var CUR=\d+", f"var CUR={n}", s)
assert a >= 1 and b == 1, (a, b)
idx.write_text(s, encoding="utf-8"); ver.write_text(json.dumps({"n": n}))
print("v%d" % n)
