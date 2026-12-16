# -*- coding: utf-8 -*-
"""修复 README：从上游原始版本恢复，再用 UTF-8 正确加中文说明"""
import io, os, subprocess

V = r"C:\Users\lzq18\Documents\deepseek-harness\default-workspace\vicetuner"
GIT = r"C:\Program Files\Git\cmd\git.exe"
README = os.path.join(V, "README.md")

# 1) 从我们的父提交（3bc7287 = 未改动的上游 v2.3.0）取原始 README
orig = subprocess.run([GIT, "-C", V, "show", "3bc7287:README.md"],
                      capture_output=True).stdout
print("原始 README 大小:", len(orig), "字节")
print("含 mojibake:", b"\xe9\x88\xa5" in orig)   # 鈥

text = orig.decode("utf-8", errors="replace")

# 2) 中文说明块（UTF-8）
zh = """> ## 简体中文汉化版（余温汉化）
> 本仓库是 [HSgod/ViceTuner](https://github.com/HSgod/ViceTuner) 的简体中文分支（v2.3.0）。
>
> * Web UI 全部界面文案已汉化：标题、设置项、说明、预设名、提示
> * 主机通知文案已汉化：就绪、写入失败、已在运行等
> * 技术名词保留原文：PSSR / VRR / LOD / OLED / RCAS / TAA2U / ATW / DRS
>
> **下载**：Releases 里的 `ViceTuner_v2.3.0.elf`
> **汉化**：余温 · [github.com/lzq960605](https://github.com/lzq960605)
>
> ---

"""

io.open(README, "w", encoding="utf-8", newline="\n").write(zh + text)
print("README 已修复，新大小:", os.path.getsize(README), "字节")

# 3) 复查
data = io.open(README, encoding="utf-8").read()
bad = [c for c in ("鈥", "锛", "鍜", "銆") if c in data]
print("修复后 mojibake 残留:", bad if bad else "无 ✅")
