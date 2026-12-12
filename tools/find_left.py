# -*- coding: utf-8 -*-
"""找 index.html 里还没汉化的英文界面文案（排除代码/URL/技术名）"""
import re, io, os

P = r"C:\Users\lzq18\Documents\deepseek-harness\default-workspace\vicetuner\ui\index.html"
html = io.open(P, encoding="utf-8").read()
js = html[html.index("<script"):]

# 白名单：技术名词 / 单位 / 标识符
OK = re.compile(
    r"^(?:[\W\d_]*)$|"
    r"^(?:OFF|ON|AUTO|Auto|auto|FPS|GPU|CPU|SoC|PS5|Pro|Base|VRR|HDR|LOD|PSSR|TAA2U|RCAS|ATW|DRS|BVH|OLED|Hz|ms|ReShade|ViceTuner|GTA ?VI|DualSense|Oberon|gfx1013|POSTFX_[A-Za-z_]+|"
    r"ce-\d+|CE-\d+|http[^ ]*|/api/[a-z]+|seg|sel|sw|toast|on|off|ok|none|GET|POST)$"
)

found = {}
for m in re.finditer(r"(['\"])((?:\\.|(?!\1)[^\\]){2,120})\1", js):
    s = m.group(2)
    if not re.search(r"[A-Za-z]{3,}", s):
        continue
    if OK.match(s.strip()):
        continue
    # 已含中文的跳过
    if re.search(r"[\u4e00-\u9fff]", s):
        continue
    # 代码味道的跳过
    if re.search(r"[{};=<>$]|function|return|querySelector|getElementById|addEventListener", s):
        continue
    # 含空格的更像文案
    if " " not in s and len(s) < 12:
        continue
    found[s] = found.get(s, 0) + 1

for s in sorted(found, key=lambda x: -len(x)):
    print("%3d | %s" % (found[s], s[:120]))
print("\n共", len(found), "条候选")
