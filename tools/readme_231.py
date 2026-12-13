# -*- coding: utf-8 -*-
"""用上游 2.3.1 README 重建 + 中文头部"""
import io, subprocess, os

V = r"C:\Users\lzq18\Documents\deepseek-harness\default-workspace\vicetuner"

# 取上游 2.3.1 的 README
up = subprocess.run(["git.exe", "-C", V, "show", "3eaa0c90:README.md"],
                    capture_output=True)
body = up.stdout.decode("utf-8", "replace")
if not body.strip():
    raise SystemExit("取不到上游 README: " + up.stderr.decode("utf-8", "replace")[:200])

HEADER = """> ## 简体中文汉化版（余温汉化）
> 本仓库是 [HSgod/ViceTuner](https://github.com/HSgod/ViceTuner) 的简体中文分支（v2.3.1）。
>
> * Web UI 全部界面文案已汉化：标题、设置项、说明、预设名、提示
> * 主机通知文案已汉化：就绪、写入失败、已在运行等
> * 技术名词保留原文：PSSR / VRR / LOD / OLED / RCAS / TAA2U / ATW / DRS
>
> **下载**：Releases 里的 `ViceTuner_v2.3.1.elf`
> **汉化**：余温 · [github.com/lzq960605](https://github.com/lzq960605)
>
> ---

"""

out = HEADER + body
io.open(os.path.join(V, "README.md"), "w", encoding="utf-8", newline="\n").write(out)
print("README 重建完成: %d 字符" % len(out))

# 校验
bad = [k for k in ("鈥?", "ï¿½") if k in out]
print("乱码残留:", bad if bad else "无 ✅")
for k in ("v2.3.1", "简体中文汉化版"):
    print("  含「%s」: %s" % (k, k in out))
