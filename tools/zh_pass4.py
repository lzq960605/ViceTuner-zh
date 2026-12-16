# -*- coding: utf-8 -*-
"""第四轮：补回 2.3.1 升级时漏掉的（之前手工改的）文案"""
import io, re, os

P = r"C:\Users\lzq18\Documents\deepseek-harness\default-workspace\vicetuner\ui\index.html"
h = io.open(P, encoding="utf-8").read()

MAP = {
    # 高清堆不兼容提示（2.3.0 曾手工改过，升级时丢了）
    "Incompatible with 帧生成 (requires 64 MB pool)":
        "与帧生成不兼容（需要 64MB 内存池）",
    "Incompatible with Frame Generation (requires 64 MB pool)":
        "与帧生成不兼容（需要 64MB 内存池）",
}

hit = 0
for a, b in MAP.items():
    if a in h:
        h = h.replace(a, b)
        hit += 1
        print("  替换:", a[:60])

# 自动保存 toast 的 OFF/ON
old = "(cur?'OFF':'ON')"
new = "(cur?'关':'开')"
if old in h:
    h = h.replace(old, new)
    hit += 1
    print("  替换: autosave toast OFF/ON")

io.open(P, "w", encoding="utf-8", newline="\n").write(h)
print("共替换 %d 处" % hit)

# 复查残留
left = []
js = h[h.index("<script"):]
for m in re.finditer(r"(['\"])((?:\\.|(?!\1)[^\\]){4,140})\1", js):
    s = m.group(2)
    if re.search(r"[\u4e00-\u9fff]", s):
        continue
    if not re.search(r"[A-Za-z]{3,}\s+[A-Za-z]{3,}", s):
        continue
    if re.search(r"[{};=<>$]|getElementById|querySelector|http|/api/|function|return", s):
        continue
    left.append(s)

print("剩余英文短语 %d 条：" % len(left))
for s in sorted(set(left))[:12]:
    print("   ", s[:110])
