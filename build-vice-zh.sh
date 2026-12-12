#!/bin/sh
# ViceTuner 2.3.0 中文版 · 在 Linux VPS 上编译
# 用法：sh build-vice-zh.sh
set -e

SDK_VER="v0.43"
SDK_DIR="/opt/ps5-payload-sdk"
WORK="$(cd "$(dirname "$0")" && pwd)"

echo "== 1. 安装编译依赖 =="
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
if apt-cache policy clang-18 2>/dev/null | grep -q "Candidate: [0-9]"; then
    apt-get install -y --no-install-recommends clang-18 lld-18 llvm-18 llvm-18-dev \
        make wget unzip ca-certificates >/dev/null
else
    echo "  官方源没有 clang-18，改用 apt.llvm.org"
    apt-get install -y --no-install-recommends wget gnupg ca-certificates lsb-release \
        software-properties-common make unzip >/dev/null
    wget -qO /etc/apt/trusted.gpg.d/apt.llvm.org.asc https://apt.llvm.org/llvm-snapshot.gpg.key
    echo "deb http://apt.llvm.org/$(lsb_release -cs)/ llvm-toolchain-$(lsb_release -cs)-18 main" \
        > /etc/apt/sources.list.d/llvm18.list
    apt-get update -qq
    apt-get install -y --no-install-recommends clang-18 lld-18 llvm-18 llvm-18-dev >/dev/null
fi

echo "== 2. 下载 PS5 payload SDK ($SDK_VER) =="
if [ ! -d "$SDK_DIR" ]; then
    wget -q -O /tmp/sdk.zip \
      "https://github.com/ps5-payload-dev/sdk/releases/download/${SDK_VER}/ps5-payload-sdk.zip"
    unzip -q -d /opt /tmp/sdk.zip
    rm -f /tmp/sdk.zip
fi
ls -d "$SDK_DIR" >/dev/null

echo "== 3. 编译 =="
export PS5_PAYLOAD_SDK="$SDK_DIR"
export LLVM_CONFIG=/usr/bin/llvm-config-18
cd "$WORK/src"
make clean >/dev/null 2>&1 || true
make

ELF=$(ls -1 ViceTuner_v*.elf | head -n1)
echo
echo "== 完成 =="
ls -lh "$ELF"
echo "输出: $WORK/src/$ELF"
echo
echo "把这个 elf 传到电脑："
echo "  scp $WORK/src/$ELF root@<你的电脑IP>:/某目录/"
