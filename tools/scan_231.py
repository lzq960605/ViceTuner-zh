# -*- coding: utf-8 -*-
"""扫描 2.3.1 汉化后的 UI，找残留英文 + 验证新增串"""
import io, re

P = r"C:\Users\lzq18\Documents\deepseek-harness\default-workspace\vicetuner\ui\index.html"
h = io.open(P, encoding="utf-8").read()

print("=== 关键串检查 ===")
for k in ["DualSense 快捷键", "L1+R1+方向键", "建议 4K 输出", "v2.3.1", "v2.2.0", "DualSense Shortcuts"]:
    print("  含「%s」: %s" % (k, k in h))

js = h[h.index("<script"):]
bad = set()
for m in re.finditer(r"(['\"])((?:\\.|(?!\1)[^\\]){4,140})\1", js):
    s = m.group(2)
    if re.search(r"[\u4e00-\u9fff]", s):
        continue
    if not re.search(r"[A-Za-z]{3,}\s+[A-Za-z]{3,}", s):
        continue
    if re.search(r"[{};=<>$]|getElementById|querySelector|http|/api/|function|return", s):
        continue
    bad.add(s)

print("\n=== 剩余英文短语 %d 条 ===" % len(bad))
for s in sorted(bad)[:15]:
    print("   ", s[:110])
