# -*- coding: utf-8 -*-
"""ViceTuner 2.3.0 Web UI 汉化：英文 → 中文对照表"""
import json, io, os

D = r"C:\Users\lzq18\Documents\deepseek-harness\default-workspace\vicetuner"

# 注意：按长度从长到短替换，避免短串先命中
MAP = {
    # ---------- HTML 结构 ----------
    "Occupied .text cave detected (likely VI-Patch or another GTAVI patch) &mdash; Frame Generation could not attach. Disable other GTAVI patches and restart the game.":
        "检测到 .text 代码洞被占用（可能是 VI-Patch 或其它 GTAVI 补丁）——帧生成无法挂载。请关闭其它 GTAVI 补丁并重启游戏。",
    "16.7 ms = 60 FPS &middot; 33.3 ms = 30 FPS": "16.7 ms = 60 帧 · 33.3 ms = 30 帧",
    "Enable before launch &middot; Mode &amp; ATW live": "启动前开启 · 模式与 ATW 实时生效",
    "Reset Camera &amp; Anti-Downgrade": "重置镜头与防降质",
    "Display, Memory &amp; Quality": "显示、内存与画质",
    "Camera &amp; Anti-Downgrade": "镜头与防降质",
    "Live Frame-Time &amp; Telemetry": "实时帧时间与遥测",
    "Instant live &middot; zero flicker": "实时生效 · 零闪烁",
    "Color, Exposure &amp; PostFX": "色彩、曝光与后期",
    "Timecycle Visual Profiles": "Timecycle 画面风格",
    "Detecting console &amp; display...": "正在检测主机与显示设备…",
    "Applies on next game launch": "下次启动游戏生效",
    "PS5 Fat / Slim Presets": "PS5 厚机 / 薄机预设",
    "Compatibility warning:": "兼容性警告：",
    "Telemetry loading...": "遥测加载中…",
    "Waiting for GTA VI": "等待 GTA VI 启动",
    "Camera &amp; World": "镜头与世界",
    "Visual Presets": "画面预设",
    "Reset Defaults": "恢复默认",
    "Save Settings": "保存设置",
    "Reset Sliders": "重置滑块",
    "Applies immediately": "立即生效",
    "PS5 Pro Presets": "PS5 Pro 预设",
    "Frame Generation": "帧生成",
    "1-click apply": "一键应用",
    "Instant live": "实时生效",
    "Performance": "性能",
    "Live Controls": "实时控制",
    "&deg;C": "℃",
    "-- FPS": "-- 帧",
    "v2.2.0": "v2.3.1",
    # ---------- 2.3.1 新增 ----------
    "DualSense Shortcuts": "DualSense 快捷键",
    "L1+R1+D-Pad live shortcuts (disable when entering phone cheat codes)":
        "L1+R1+方向键 实时快捷键（输入手机作弊码时请关闭）",
    "4K recommended; match PS5 &amp; in-game HDR if using 1080p on 4K TV":
        "建议 4K 输出；在 4K 电视上用 1080p 时需匹配 PS5 与游戏内 HDR",

    # ---------- 预设名 ----------
    "40 &rarr; 80 FrameGen": "40 → 80 帧生成",
    "30 &rarr; 60 FrameGen": "30 → 60 帧生成",
    "Unlocked 60 FPS": "解锁 60 帧",
    "Locked 40 FPS": "锁定 40 帧",
    "HighRes 80%": "高清 80%",
    "Vice City Neon": "罪恶都市霓虹",
    "Crisp &amp; Clear": "清晰锐利",
    "Filmic Cinema": "电影质感",
    "Natural Daylight": "自然日光",
    "OLED True Black": "OLED 纯黑",
    "Tropical HDR": "热带 HDR",
    "Teal &amp; Orange": "青橙色调",
    "Neo-Noir B&amp;W": "新黑色电影黑白",
    "Emerald Cinema": "祖母绿电影",
    "Vintage Sepia": "复古棕褐",
    "Cyberpunk 2084": "赛博朋克 2084",
    "Gritty Liberty": "粗粝自由城",
    "Miami Sunset": "迈阿密日落",
    "Clear Night": "通透夜景",
    "80s VHS Retro": "80 年代录像带",
    "Stock": "原版",

    # ---------- 预设描述 ----------
    "50% Res &middot; LOD 80% &middot; 120Hz VRR &middot; Smooth FG &middot; LowShad/Refl/Vol":
        "50% 渲染 · LOD 80% · 120Hz VRR · 平滑帧生成 · 低阴影/反射/体积",
    "50% Res &middot; LOD 80% &middot; Smooth FG &middot; Best for 60Hz TVs &amp; 30 FPS":
        "50% 渲染 · LOD 80% · 平滑帧生成 · 最适合 60Hz 电视 & 30 帧",
    "55% Res &middot; 120Hz Auto &middot; Native (No FG) &middot; NoMB":
        "55% 渲染 · 120Hz 自动 · 原生（不开帧生成）· 关动态模糊",
    "50% Res (1080p&rarr;4K) &middot; 60Hz VRR &middot; No FG":
        "50% 渲染（1080p→4K）· 60Hz VRR · 不开帧生成",
    "60% Res (PSSR) &middot; 120Hz VRR &middot; Smooth FG": "60% 渲染（PSSR）· 120Hz VRR · 平滑帧生成",
    "60% Res (PSSR) &middot; Smooth FG &middot; Best for 60Hz TVs &amp; 30 FPS":
        "60% 渲染（PSSR）· 平滑帧生成 · 最适合 60Hz 电视 & 30 帧",
    "60% Res &middot; 120Hz Auto &middot; Native PSSR": "60% 渲染 · 120Hz 自动 · 原生 PSSR",
    "55% Res (PSSR) &middot; 60Hz VRR &middot; No FG": "55% 渲染（PSSR）· 60Hz VRR · 不开帧生成",
    "3072&times;1728 PSSR &middot; Pro HighRes &middot; 40 FPS": "3072×1728 PSSR · Pro 高清堆 · 40 帧",
    "Original Rockstar lighting &amp; colors": "Rockstar 原版光照与色彩",
    "Vibrant neon glow &amp; magenta/cyan pop": "浓烈霓虹辉光，洋红/青色更突出",
    "Clean lens (no grain/vignette) + far LOD": "干净镜头（无颗粒/暗角）+ 更远 LOD",
    "Hable filmic curve with deeper contrast": "Hable 电影曲线，对比更深",
    "2.5x stars &amp; neon reflections at night": "夜间星光 2.5 倍、霓虹反射更强",
    "Warm golden-hour amber &amp; tropical bloom": "暖金色黄昏与热带光晕",
    "Deep OLED blacks &amp; punchy highlights": "OLED 深黑与高光更有冲击力",
    "Neutral photorealistic balance": "中性写实平衡",
    "Cool cyan nights &amp; 2.8x neon reflections": "冷青夜色，霓虹反射 2.8 倍",
    "Cool desaturated GTA IV atmosphere": "冷调低饱和，GTA IV 氛围",
    "Cool emerald-green film tint &amp; deep shadows": "冷调祖母绿胶片色与深阴影",
    "High-contrast monochrome cinema": "高对比黑白电影感",
    "Hollywood blockbuster filmic color grading": "好莱坞大片调色",
    "Warm analog tape glow, grain &amp; lifted blacks": "暖调磁带辉光、颗粒与抬黑",
    "Warm sun-bleached analog film postcard": "暖调晒褪色胶片明信片",
    "Bright Leonida beach colors &amp; far horizon": "明亮的莱奥尼达海滩色与更远地平线",

    # ---------- 徽章 ----------
    "Best FG": "帧生成最佳",
    "60 Hz TV": "60Hz 电视",
    "Quality": "画质",

    # ---------- 设置行标题 l ----------
    "PS5 GPU RCAS Sharpness": "PS5 GPU RCAS 锐化",
    "PS5 Reflex / Anti-Lag": "PS5 Reflex 低延迟",
    "Depth-Based GPU Effect": "基于深度的 GPU 效果",
    "PS5 Pro Half-Res RT": "PS5 Pro 半分辨率光追",
    "PS5 Pro HighRes Heap": "PS5 Pro 高清堆",
    "Base PS5 HighRes Heap": "基础版 PS5 高清堆",
    "PS5 Pro Upscaler": "PS5 Pro 上采样器",
    "Action-Mode Quality Lock": "动作模式画质锁定",
    "CE-108255-1 Close Fix": "CE-108255-1 关闭修复",
    "Sky &amp; Side Darkening Fix": "天空与侧边变暗修复",
    "Dynamic Resolution (DRS)": "动态分辨率（DRS）",
    "Disable Chromatic Aberration": "关闭色差",
    "Disable Film Grain": "关闭胶片颗粒",
    "Disable Lens Distortion": "关闭镜头畸变",
    "Disable Vignette": "关闭暗角",
    "Dynamic Weather": "动态天气",
    "DoF Focus Distance": "景深对焦距离",
    "DualSense ATW": "DualSense 异步时间扭曲",
    "Color Temperature": "色温",
    "Boot LOD Scale": "启动 LOD 比例",
    "Output Resolution": "输出分辨率",
    "HDMI Refresh Rate": "HDMI 刷新率",
    "Low Reflections": "低反射",
    "Low Shadows Tier": "低阴影级别",
    "Low Volumetrics": "低体积效果",
    "Motion Blur": "动态模糊",
    "LOD Lock 1.0": "LOD 锁定 1.0",
    "Low RT BVH": "低光追 BVH",
    "FG Mode": "帧生成模式",
    "Render Scale %": "渲染比例 %",
    "Saturation": "饱和度",
    "Exposure": "曝光",
    "Bloom": "光晕",
    "FPS Cap": "帧率上限",
    "VRR LFC": "VRR 低帧补偿",

    # ---------- 设置行说明 s ----------
    "2x FPS via PS5 Oberon shader (enable before launch to reserve 64 MB buffer; pause/resume live once active)":
        "用 PS5 Oberon 计算着色器把帧数翻倍（启动前开启以预留 64MB 缓冲；生效后暂停/恢复可实时切换）",
    "Low-Latency 2x: 0 lag &middot; Smooth 2x: N-1&harr;N (30&rarr;60 / 40&rarr;80) &middot; Smooth 3x: experimental 40&rarr;120":
        "低延迟 2 倍：0 延迟 · 平滑 2 倍：N-1↔N（30→60 / 40→80）· 平滑 3 倍：实验性 40→120",
    "Native Oberon gfx1013 Contrast Adaptive Sharpening on generated frames (~0.12 ms; requires active FG, balances":
        "在生成帧上使用原生 Oberon gfx1013 对比度自适应锐化（约 0.12ms；需开启帧生成）",
    "Caps CPU render queue to 1 frame via GPU EOP fence (-15 to 25 ms lag; requires active FG, best when GPU-bound":
        "用 GPU EOP 栅栏把 CPU 渲染队列压到 1 帧（-15～25ms 延迟；需开启帧生成，GPU 瓶颈时最佳）",
    "Requires active FG (R32F depth): FG Sharpen (foreground-only RCAS, requires RCAS Sharpness > 0%) or Depth DoF":
        "需要开启帧生成（R32F 深度）：前景 RCAS 锐化（需锐化 > 0%）或景深虚化",
    "Experimental heap expansion on Base PS5 for res_pct &gt; 67% (incompatible with Frame Generation)":
        "基础版 PS5 实验性堆扩展，用于渲染比例 > 67%（与帧生成不兼容）",
    "Live right-stick camera prediction on generated frames (-8 to 12.5 ms camera latency)":
        "在生成帧上做右摇杆镜头预测（镜头延迟 -8～12.5ms）",
    "Repeats real frames at the display so 120Hz VRR stays smooth below the FPS cap range. No GPU cost":
        "在显示端重复真实帧，让 120Hz VRR 在低于帧率上限时依然顺滑。不额外消耗 GPU",
    "Switches the seasonal weather cycle — changes gradually over a few minutes (not instant)":
        "切换季节天气循环——几分钟内渐变（不是瞬间切换）",
    "Scales render % down live to hold target FPS (needs res_pct > 0)":
        "实时下调渲染比例以稳住目标帧率（需要渲染比例 > 0）",
    "Reversed-Z focal plane for Depth DoF (Near = character close-up, Far = street/cars)":
        "景深所用的反向 Z 焦平面（近 = 人物特写，远 = 街道车辆）",
    "Tier 1 = 1280 map (best look); 2-3 = aggressive cuts": "1 级 = 1280 贴图（画质最好）；2-3 级 = 激进削减",
    "Use TAA2U instead of PSSR on PS5 Pro": "PS5 Pro 上改用 TAA2U 而不是 PSSR",
    "Required for res_pct > 66% on PS5 Pro": "PS5 Pro 上渲染比例 > 66% 时必需",
    "Stops silent background terrain &amp; grass LOD cuts": "阻止后台地形与草地被静默降 LOD",
    "Blocks shadow/fog cuts during chases &amp; action": "阻止追逐/动作场景中阴影与雾被削减",
    "Prevents crash when closing GTA VI": "防止关闭 GTA VI 时崩溃",
    "Removes edge darkening (POSTFX_DynamicGradient)": "去除边缘变暗（POSTFX_DynamicGradient）",
    "Removes subtle fish-eye edge warp (great with high FOV)": "去除轻微鱼眼边缘变形（高 FOV 时效果明显）",
    "Negative = cool blue, positive = warm sunset": "负值 = 冷蓝，正值 = 暖夕阳",
    "Auto enables 120Hz when TV supports it": "电视支持时自动启用 120Hz",
    "Base PS5 RT tier on Pro for higher FPS": "在 Pro 上使用基础版光追档位换取更高帧率",
    "128px reflection map for extra GPU headroom": "128px 反射贴图，节省 GPU 开销",
    "Lighter RT acceleration structure": "更轻量的光追加速结构",
    "Lighter clouds &amp; fog raymarching": "更轻量的云与雾光线步进",
    "Draw distance % (Stock = default)": "绘制距离百分比（原版 = 默认）",
    "Color vibrancy (0.00 = B&amp;W)": "色彩鲜艳度（0.00 = 黑白）",
    "55-60% ideal for FG; >66% needs HighRes Heap": "55-60% 最适合帧生成；>66% 需要高清堆",
    "4K recommended for best TAA2U/PSSR sharpness": "建议 4K 输出，TAA2U/PSSR 最锐利",
    "OFF recommended for FrameGen &amp; sharp pans": "开帧生成或快速转视角时建议关闭",
    "Cleaner image without noise": "画面更干净、无噪点",
    "Removes RGB edge fringing": "去除 RGB 边缘彩边",
    "Removes dark screen corners": "去除画面四角暗角",
    "Brightness offset": "亮度偏移",
    "Glow intensity": "光晕强度",
    "30 for 30&rarr;60 FG, 40 for 120Hz, 60 for VRR": "30→60 帧生成填 30，120Hz 填 40，VRR 填 60",

    # ---------- toast ----------
    "Camera &amp; Anti-Downgrade reset": "镜头与防降质已重置",
    "Sliders reset": "滑块已重置",
    "Aspect: ": "画面比例：",
    "Profile: ": "风格：",
}


def build():
    src = os.path.join(D, "ui", "index.html")
    html = io.open(src, encoding="utf-8").read()

    # 备份原版
    bak = os.path.join(D, "ui", "index.en.html")
    if not os.path.exists(bak):
        io.open(bak, "w", encoding="utf-8", newline="\n").write(html)

    # 长串优先
    items = sorted(MAP.items(), key=lambda kv: -len(kv[0]))
    hit, miss = 0, []
    for en, zh in items:
        if en in html:
            html = html.replace(en, zh)
            hit += 1
        else:
            miss.append(en)

    io.open(src, "w", encoding="utf-8", newline="\n").write(html)
    print("替换成功 %d / %d 条" % (hit, len(items)))
    if miss:
        print("未命中 %d 条（可能写法不同）：" % len(miss))
        for m in miss[:15]:
            print("   ", m[:90])


if __name__ == "__main__":
    build()
