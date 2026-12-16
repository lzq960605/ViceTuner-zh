# -*- coding: utf-8 -*-
"""扫描 PBZ_Save_Editor.exe：判断框架 + 找界面字符串"""
import re, sys

P = r"C:\Users\lzq18\Desktop\pbz save editor for ps5\pbz save editor for ps5\PBZ_Save_Editor.exe"
data = open(P, "rb").read()
print("大小: %.1f MB" % (len(data) / 1024 / 1024))

ascii_markers = [b"<!DOCTYPE", b"<html", b"<div", b"app.asar", b"pkg/prelude",
                 b"node_modules", b"Go build", b"rustc", b"tauri", b"Electron",
                 b"VB5!", b"Python", b"UPX"]
utf16_markers = ["<!DOCTYPE", "<html", "Save Editor", "Equipment", "PBZ"]

print("\n=== ASCII 标记 ===")
for m in ascii_markers:
    i = data.find(m)
    print("  %-16s %s" % (m.decode("ascii", "replace"), ("@0x%x" % i) if i >= 0 else "未找到"))

print("\n=== UTF-16LE 标记 ===")
for s in utf16_markers:
    b = s.encode("utf-16-le")
    i = data.find(b)
    print("  %-16s %s" % (s, ("@0x%x" % i) if i >= 0 else "未找到"))

# 找可打印长串里像 UI 文案的
print("\n=== 可疑界面文案（英文长句，前 40 条）===")
pat = re.compile(rb"[\x20-\x7e]{18,120}")
hits = []
for m in pat.finditer(data):
    s = m.group().decode("ascii", "ignore")
    if re.search(r"[A-Za-z]{3,}\s+[A-Za-z]{3,}\s+[A-Za-z]{3,}", s) and not re.search(r"[\\/{}<>;=]", s):
        if any(k in s for k in ("save", "Save", "level", "Level", "item", "Item", "equip", "Equip",
                                "currency", "Currency", "character", "Character", "health", "attack")):
            hits.append((m.start(), s))
for off, s in hits[:40]:
    print("  0x%08x  %s" % (off, s[:100]))
print("命中总数:", len(hits))
