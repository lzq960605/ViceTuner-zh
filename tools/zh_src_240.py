# -*- coding: utf-8 -*-
import io, os
D = r"C:\Users\lzq18\Documents\deepseek-harness\default-workspace\vicetuner"

def apply(rel, pairs):
    p = os.path.join(D, rel)
    s = io.open(p, encoding="utf-8").read()
    miss = []
    for a, b in pairs:
        if a not in s:
            miss.append(a[:60]); continue
        s = s.replace(a, b)
    io.open(p, "w", encoding="utf-8", newline="").write(s)
    print("%-28s 替换 %d，未命中 %d" % (rel, len(pairs)-len(miss), len(miss)))
    for m in miss: print("   未命中:", m)

# 1) gtavi-unlockfps.c：系统通知
apply("src/gtavi-unlockfps.c", [
 ('notify("%s eboot bytes do not match supported build. Nothing changed.",',
  'notify("%s eboot 字节与支持的构建不匹配，未做任何修改。",'),
 ('notify("couldn\'t read %s memory. Nothing changed.", titleid);',
  'notify("无法读取 %s 内存，未做任何修改。", titleid);'),
 ('notify("high-res heap not applied; using %ux%u. Start GTAVI after this payload.",',
  'notify("高清堆未生效，改用 %ux%u。请在本 payload 之后启动 GTA6。",'),
 ('notify("write failed. Restart GTAVI and check %s", LOG_PATH);',
  'notify("写入失败。请重启 GTA6 并检查 %s", LOG_PATH);'),
 ('notify("already running, this copy exits");',
  'notify("已在运行，本实例退出");'),
 ('notify_raw("ViceTuner v%s\\nReady at %s", TOOL_VERSION, vt_url);',
  'notify_raw("ViceTuner v%s\\n已就绪：%s", TOOL_VERSION, vt_url);'),
])

# 2) vt_bridge.c：DualSense 快捷键提示
apply("src/vt/vt_bridge.c", [
 ('g_io.notify_fn("ViceTuner: Minigame Mode (30 FPS)\\nPress L1+R1+Down to restore");',
  'g_io.notify_fn("ViceTuner：小游戏模式（30 帧）\\n按 L1+R1+下 恢复");'),
 ('g_io.notify_fn("ViceTuner: Restored %u FPS", g_st.cfg.fps);',
  'g_io.notify_fn("ViceTuner：已恢复 %u 帧", g_st.cfg.fps);'),
 ('g_io.notify_fn("ViceTuner: Preset %u/%u\\n%s",',
  'g_io.notify_fn("ViceTuner：预设 %u/%u\\n%s",'),
 ('static const char *const mnames[3] = { "Low-Latency 2x", "Smooth 2x", "Smooth 3x" };',
  'static const char *const mnames[3] = { "低延迟 2x", "平滑 2x", "平滑 3x" };'),
 ('g_io.notify_fn("ViceTuner: FrameGen -> %s", mnames[g_st.cfg.fg_mode]);',
  'g_io.notify_fn("ViceTuner：帧生成 → %s", mnames[g_st.cfg.fg_mode]);'),
 ('g_io.notify_fn("ViceTuner: FrameGen is OFF\\nEnable in Web UI before launch");',
  'g_io.notify_fn("ViceTuner：帧生成已关闭\\n请先在网页界面开启后再启动游戏");'),
 ('g_io.notify_fn("ViceTuner: Live Render Scale\\nSet Render Scale > 0%% before launch");',
  'g_io.notify_fn("ViceTuner：实时渲染比例\\n请先把渲染比例设为 > 0 并重启");'),
 ('g_io.notify_fn("ViceTuner: Render Scale 45%%\\nRaise boot Render Scale to cycle higher");',
  'g_io.notify_fn("ViceTuner：渲染比例 45%%\\n提高启动渲染比例可切换更高");'),
 ('g_io.notify_fn("ViceTuner: Render Scale %u%% (%ux%u)\\nL1+R1+R3 to cycle (max %u%%)",',
  'g_io.notify_fn("ViceTuner：渲染比例 %u%%（%ux%u）\\nL1+R1+R3 切换（上限 %u%%）",'),
])

# 3) vt_timecycle.c：画面风格名字（与 Web UI 一致）
apply("src/vt/vt_timecycle.c", [
 ('    "Stock",\n    "Vice City Neon",\n    "Crisp & Clear",\n    "Filmic Cinema",\n    "Clear Night",\n    "Miami Sunset",\n    "OLED True Black",\n    "Natural Daylight",\n    "Gritty Liberty",\n    "Neo-Noir B&W",\n    "Cyberpunk 2084",\n    "80s VHS Retro",\n    "Tropical HDR",\n    "Teal & Orange",\n    "Vintage Sepia",\n    "Emerald Cinema"',
  '    "原版",\n    "罪恶都市霓虹",\n    "清晰锐利",\n    "电影胶片",\n    "清澈夜景",\n    "迈阿密日落",\n    "OLED 真黑",\n    "自然日光",\n    "硬派自由城",\n    "新黑色电影 黑白",\n    "赛博朋克 2084",\n    "80 年代 VHS 复古",\n    "热带 HDR",\n    "青橙色调",\n    "复古棕褐",\n    "翡翠电影"'),
])
