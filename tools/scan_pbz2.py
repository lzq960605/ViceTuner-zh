# -*- coding: utf-8 -*-
"""列出 PBZ_Save_Editor.exe 里的 UTF-16LE 字符串（找 UI 文案）"""
import re

P = r"C:\Users\lzq18\Desktop\pbz save editor for ps5\pbz save editor for ps5\PBZ_Save_Editor.exe"
data = open(P, "rb").read()

# UTF-16LE 可打印串：字符在 0x20-0x7E 或全角/CJK
pat = re.compile((r"(?:[\x20-\x7e]\x00){4,200}").encode())
out = []
for m in pat.finditer(data):
    s = m.group().decode("utf-16-le", "ignore")
    out.append((m.start(), s))

print("UTF-16 串数量:", len(out))
print("\n=== 前 30 条（0x70000 附近）===")
for off, s in out:
    if 0x74000 <= off <= 0x78000:
        print("  0x%08x  %s" % (off, s[:90]))

print("\n=== 疑似界面标签（含关键词）===")
kw = ("Save", "Load", "Item", "Equip", "Level", "Money", "Currency", "Health",
      "Attack", "Defence", "Defense", "Player", "Character", "Add", "Edit", "Max",
      "Slot", "File", "Open", "Export", "Apply", "Reset", "Search", "Inventory")
shown = 0
for off, s in out:
    if any(k in s for k in kw) and len(s) >= 4 and shown < 60:
        print("  0x%08x  %s" % (off, s[:100]))
        shown += 1
print("（共显示 %d 条）" % shown)
