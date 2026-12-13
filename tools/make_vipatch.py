# -*- coding: utf-8 -*-
"""生成 VI-Patch 配置：关掉与 ViceTuner 重复的功能，保留游戏内容类"""
import io

SRC = r"C:\Users\lzq18\Desktop\vipatch_zh_edit.txt"

# 当前内容（从主机读到的原文）
lines = """# VI-Patch Payload 1.9.5: 1 = on, 0 = off. Edit over FTP; it is read again
# every time GTA VI starts (the payload stays running until rest mode / power off).
# 1080p = render at 1080p instead of 1440p (use with 60 FPS for a steadier frame rate).
# 40 FPS needs 120 Hz output (the 120 Hz switch does it; on a 60 Hz TV it gives 20).
# Use 60 FPS OR 40 FPS, not both.
# 120 Hz = the payload switches the video output to 120 Hz itself (no PS Patch System needed; the display must support it).
# First person: R3 + D-pad Right. No clothing: R3 + D-pad Down. Freecam: R3 + D-pad Left.
# Radio: L3 + D-pad Right/Left = next/previous song on Custom. In the wheel on Custom: R2 / L2 = next/previous song, L3 = next folder (subfolders of radio/).
# Gyro aim: VI-PATCH tab > Camera > Gyro Aim (hold L2 on foot, turn the controller); more in gyro.txt.
# FOV: field of view from fov.txt (third person, fov=150), changed live while you play.
# Radio: music in /data/vi-patch/radio or USB:/radio plays on the Custom station of the radio wheel.
# Color filter: Color Filter and Filter Strength rows in the VI-PATCH tab (colorfilter.txt).
# No criminal profile: crimes no longer lower your criminal profile; it always shows Professional.
# Explosion dismemberment: every explosion near a person blows arms, legs and heads off (also dead bodies).
#
# 2026-12-12: 与 ViceTuner 共用时的分工（余温）
#   ViceTuner 负责：帧率/分辨率、120Hz、帧生成、ReShade 调色、后期开关、
#                  FOV/超广角、防降质、动态天气、CE-108255-1 关闭修复
#   所以下面这些 VI-Patch 重复项全部关闭，避免两个 payload 抢同一个钩子
#   保留的都是纯游戏内容类（角色替换/无删减/解锁设置），不碰渲染管线

60 FPS=0
40 FPS=0
1080p=0
720p=0
First person=0
No Vignette=0
No depth of field=0
No lens flare=0
No Motion Blur=0
No Bloom=0
No Camera Shake=0
Freecam=0
Gyro aim=0
120 Hz=0
Custom radio=0
Skip intro logos=0
Weather fix=0
Weather fix Classic=0
No clothing=0
Mandy replaces Lucia=0
Vicky replaces Lucia=1
Close game fix=0
Uncensored=1
PS5 preset on PS5 Pro with PSSR=0
PS5 preset on PS5 Pro with TAA=0
No Dark Edges=0
Gore dead bodies=0
No criminal profile=0
Explosion dismemberment=0
Unlock hidden settings=1
Ultrawide 21:9=0
Ultrawide 32:9=0
FOV=0
"""

io.open(SRC, "w", encoding="utf-8", newline="\n").write(lines)
print("已生成", SRC, "共", len(lines.splitlines()), "行")

# 校验：统计改动
import re
old_on = {"60 FPS", "FOV", "Weather fix", "Close game fix", "No Vignette",
          "No depth of field", "No Motion Blur", "No Bloom", "No lens flare", "No Dark Edges"}
kv = {}
for ln in lines.splitlines():
    m = re.match(r"^([^#=\n][^=]*)=(\d)$", ln.strip())
    if m:
        kv[m.group(1).strip()] = m.group(2)
print("\n关掉的项目：")
for k in sorted(old_on):
    print("  %-22s = %s" % (k, kv.get(k, "?")))
print("\n保留开启：")
for k, v in kv.items():
    if v == "1":
        print("  ", k)
