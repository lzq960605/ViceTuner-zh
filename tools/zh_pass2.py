# -*- coding: utf-8 -*-
"""第二轮汉化：选项名数组 + 动态提示"""
import io, os, re

P = r"C:\Users\lzq18\Documents\deepseek-harness\default-workspace\vicetuner\ui\index.html"
html = io.open(P, encoding="utf-8").read()

MAP = {
    # ---- 选项名数组 ----
    "names:['Low-Latency','Smooth 2x','Smooth 3x']": "names:['低延迟','平滑 2x','平滑 3x']",
    "names:['OFF','FG Sharpen','Depth DoF']": "names:['关','帧生成锐化','景深虚化']",
    "names:['Very Near','Near','Balanced','Medium','Far']": "names:['极近','近','均衡','中','远']",
    "names:['OFF','Auto (Chapter)','Foggy Cycle','Rainy Cycle','Sunny Cycle','Stormy Cycle']":
        "names:['关','自动（按章节）','雾天循环','雨天循环','晴天循环','暴风雨循环']",
    "names:['OFF','30 FPS','40 FPS','60 FPS']": "names:['关','30 帧','40 帧','60 帧']",
    "names:['Auto','60 Hz','120 Hz']": "names:['自动','60Hz','120Hz']",
    "names:['原版','Tier 1','Tier 2','Tier 3']": "names:['原版','1 级','2 级','3 级']",
    "names:['OFF','20%','35%','50%','70%','85%','100%']": "names:['关','20%','35%','50%','70%','85%','100%']",

    # ---- 动态提示 ----
    "Enable 帧生成 runtime to use Reflex": "开启帧生成后才能使用 Reflex",
    "Enable 帧生成 to use GPU Post-Processing": "开启帧生成后可使用 GPU 后期",
    "Enable 帧生成 to use Depth GPU Effects": "开启帧生成后可使用深度效果",
    "Enable 帧生成 to use ATW": "开启帧生成后可使用 ATW",
    "Enable 帧生成 to pick a mode": "开启帧生成后可选择模式",
    "Select Depth DoF above to tune focus": "先在上面选「景深虚化」再调对焦",
    "Not used while 帧生成 is on": "帧生成开启时不生效",
    "PS5 HDMI VRR is OFF (enable VRR in PS5 Settings &rarr; Screen and Video)":
        "PS5 HDMI VRR 已关闭（请在 PS5 设置 › 屏幕和视频 中开启）",
    "Saved to /data/vicetuner/config.txt": "已保存到 /data/vicetuner/config.txt",
    "Config reset to defaults": "已恢复默认设置",
    "ON (Smooth 3x)": "开启（平滑 3x）",
    "ON (Smooth 2x)": "开启（平滑 2x）",
    "ON (Low-Latency)": "开启（低延迟）",

    # ---- 状态栏 / 其它 ----
    "PS5 Fat / Slim": "PS5 厚机 / 薄机",
    "Display --": "显示 --",
    "'PS5 HDMI VRR is OFF": "'PS5 HDMI VRR 已关闭",
}

hit, miss = 0, []
for a, b in sorted(MAP.items(), key=lambda kv: -len(kv[0])):
    if a in html:
        html = html.replace(a, b)
        hit += 1
    else:
        miss.append(a)

io.open(P, "w", encoding="utf-8", newline="\n").write(html)
print("替换 %d / %d" % (hit, len(MAP)))
for m in miss:
    print("  未命中:", m[:80])

# 复查残留
left = []
js = html[html.index("<script"):]
for m in re.finditer(r"(['\"])((?:\\.|(?!\1)[^\\]){3,120})\1", js):
    s = m.group(2)
    if re.search(r"[\u4e00-\u9fff]", s):
        continue
    if not re.search(r"[A-Za-z]{3,}\s+[A-Za-z]{3,}", s):
        continue
    if re.search(r"[{};=<>$]|getElementById|querySelector|http|/api/", s):
        continue
    left.append(s)
left = sorted(set(left))
print("\n剩余英文短语 %d 条：" % len(left))
for s in left[:30]:
    print("   ", s[:100])
