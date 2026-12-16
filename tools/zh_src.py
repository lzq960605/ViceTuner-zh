# -*- coding: utf-8 -*-
"""ViceTuner 2.3.0 源码通知文案汉化 + JS 语法自检"""
import io, os, re, subprocess

D = r"C:\Users\lzq18\Documents\deepseek-harness\default-workspace\vicetuner"
C = os.path.join(D, "src", "gtavi-unlockfps.c")

MAP = {
    "%s eboot bytes do not match supported build. Nothing changed.":
        "%s eboot 字节与支持的构建不匹配，未做任何修改。",
    "couldn't read %s memory. Nothing changed.":
        "无法读取 %s 内存，未做任何修改。",
    "high-res heap not applied; using %ux%u. Start GTAVI after this payload.":
        "高清堆未生效，改用 %ux%u。请在本 payload 之后启动 GTAVI。",
    "write failed. Restart GTAVI and check %s":
        "写入失败。请重启 GTAVI 并检查 %s",
    "already running, this copy exits":
        "已在运行，本实例退出",
    "ViceTuner v%s\\nReady at %s":
        "ViceTuner v%s\\n已就绪：%s",
}

src = io.open(C, encoding="utf-8", errors="ignore").read()
bak = os.path.join(D, "src", "gtavi-unlockfps.en.c")
if not os.path.exists(bak):
    io.open(bak, "w", encoding="utf-8", newline="\n").write(src)

hit = 0
for en, zh in MAP.items():
    if en in src:
        src = src.replace(en, zh)
        hit += 1
    else:
        print("未命中:", en[:70])

io.open(C, "w", encoding="utf-8", newline="\n").write(src)
print("C 通知文案替换 %d / %d" % (hit, len(MAP)))

# ---- JS 语法自检 ----
html = io.open(os.path.join(D, "ui", "index.html"), encoding="utf-8").read()
m = re.search(r"<script>([\s\S]*)</script>", html)
if m:
    js = m.group(1)
    tmp = os.path.join(D, "_check.js")
    io.open(tmp, "w", encoding="utf-8", newline="\n").write(js)
    r = subprocess.run(["node", "--check", tmp], capture_output=True)
    print("JS 语法:", "OK" if r.returncode == 0 else r.stderr.decode("utf-8", "ignore")[:400])
    os.remove(tmp)

# ---- 剩余英文检查（显示字段）----
left = []
for key in ("n", "d", "l", "s", "t"):
    for mm in re.finditer(r"[{,]\s*" + key + r":\s*(['\"])((?:\\.|(?!\1)[^\\])*?)\1", html):
        v = mm.group(2)
        if re.search(r"[A-Za-z]{3,}", v) and not re.fullmatch(r"[A-Za-z0-9 :%./&;\\-]+", v):
            left.append(v)
        elif re.fullmatch(r"[A-Za-z0-9 :%./&;\\-]+", v) and re.search(r"[A-Za-z]{4,}", v):
            left.append(v)
left = sorted(set(left))
print("\n仍含英文的显示字段 %d 条（技术名词属正常）：" % len(left))
for v in left[:40]:
    print("   ", v[:100])
