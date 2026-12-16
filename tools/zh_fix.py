# -*- coding: utf-8 -*-
"""修补 3 处没翻译干净的英文尾巴"""
import io, os

P = r"C:\Users\lzq18\Documents\deepseek-harness\default-workspace\vicetuner\ui\index.html"
html = io.open(P, encoding="utf-8").read()

PATCH = {
    "在生成帧上使用原生 Oberon gfx1013 对比度自适应锐化（约 0.12ms；需开启帧生成） softness at 50% res)":
        "在生成帧上使用原生 Oberon gfx1013 对比度自适应锐化（约 0.12ms；需开启帧生成，50% 渲染比例下平衡锐度与柔和度）",
    "用 GPU EOP 栅栏把 CPU 渲染队列压到 1 帧（-15～25ms 延迟；需开启帧生成，GPU 瓶颈时最佳） ~99% e.g. Low-Latency 2x)":
        "用 GPU EOP 栅栏把 CPU 渲染队列压到 1 帧（-15～25ms 延迟；需开启帧生成，GPU 瓶颈时最佳，约 99% 命中，如低延迟 2 倍）",
    "需要开启帧生成（R32F 深度）：前景 RCAS 锐化（需锐化 > 0%）或景深虚化 (background bokeh)":
        "需要开启帧生成（R32F 深度）：前景 RCAS 锐化（需锐化 > 0%）或景深虚化（背景散景）",
    "40→120 FPS (120 Hz)": "40→120 FPS（120Hz）",
}

hit = 0
for a, b in PATCH.items():
    if a in html:
        html = html.replace(a, b)
        hit += 1
    else:
        print("未命中:", a[:60])

io.open(P, "w", encoding="utf-8", newline="\n").write(html)
print("修补 %d / %d" % (hit, len(PATCH)))

# 复查
import re
left = []
for key in ("n", "d", "l", "s", "t"):
    for m in re.finditer(r"[{,]\s*" + key + r":\s*(['\"])((?:\\.|(?!\1)[^\\])*?)\1", html):
        v = m.group(2)
        if re.search(r"\([^)]*\)\s*[a-zA-Z]{2,}", v) or re.search(r"[\u4e00-\u9fff]\s{2,}[a-zA-Z]", v):
            left.append(v)
print("复查：可疑残留 %d 条" % len(left))
for v in left[:10]:
    print("  ", v[:120])
