# -*- coding: utf-8 -*-
"""定位界面字符串表：找窗口标题与常见 GUI 标签"""
import re

P = r"C:\Users\lzq18\Desktop\pbz save editor for ps5\pbz save editor for ps5\PBZ_Save_Editor.exe"
data = open(P, "rb").read()

for probe in ["v1.0 by Abu Atiyah", "Abu Atiyah", "Save Editor v1", "Health", "Stamina", "Level", "Money"]:
    for enc, name in (("ascii", "ASCII"), ("utf-16-le", "UTF16")):
        try:
            b = probe.encode(enc)
        except Exception:
            continue
        idx = data.find(b)
        if idx >= 0:
            print("%-22s %-6s @0x%08x" % (probe, name, idx))
            # 打印附近 300 字节的可打印内容
            chunk = data[max(0, idx - 200): idx + 400]
            txt = chunk.decode("utf-16-le", "ignore") if enc == "utf-16-le" else chunk.decode("latin-1", "ignore")
            txt = re.sub(r"[^\x20-\x7e\u4e00-\u9fff]", " ", txt)
            txt = re.sub(r"\s{2,}", " ", txt)
            print("    附近: ", txt[:260])
