# -*- coding: utf-8 -*-
"""第三轮：镜头页两行内联文案"""
import io, re, subprocess, os

P = r"C:\Users\lzq18\Documents\deepseek-harness\default-workspace\vicetuner\ui\index.html"
h = io.open(P, encoding="utf-8").read()

MAP = {
    "Camera FOV Multiplier": "镜头视野倍率",
    "Wider field of view (0.70x &ndash; 1.40x)": "扩大视野范围（0.70x – 1.40x）",
    "Ultrawide Aspect Ratio": "超宽屏比例",
    "Fix 3D proportions on 21:9 / 32:9 monitors": "修正 21:9 / 32:9 显示器上的 3D 比例",
}

hit = 0
for a, b in MAP.items():
    if a in h:
        h = h.replace(a, b)
        hit += 1
    else:
        print("未命中:", a)

io.open(P, "w", encoding="utf-8", newline="\n").write(h)
print("替换 %d / %d" % (hit, len(MAP)))

# 再扫一遍所有 innerHTML 里的英文
left = []
for m in re.finditer(r"innerHTML='([^']{10,300})'", h):
    s = m.group(1)
    if re.search(r"[\u4e00-\u9fff]", s):
        continue
    if re.search(r"[A-Za-z]{3,}\s+[A-Za-z]{3,}", s):
        left.append(s)
print("innerHTML 里剩余英文 %d 条：" % len(left))
for s in left[:10]:
    print("  ", s[:120])

# JS 语法
m = re.search(r"<script>([\s\S]*)</script>", h)
tmp = os.path.join(os.path.dirname(P), "_chk.js")
io.open(tmp, "w", encoding="utf-8", newline="\n").write(m.group(1))
r = subprocess.run(["node", "--check", tmp], capture_output=True)
print("JS:", "OK" if r.returncode == 0 else r.stderr.decode("utf-8", "ignore")[:200])
os.remove(tmp)
