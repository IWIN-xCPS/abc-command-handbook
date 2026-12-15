# `read_cex`

[English](../../en/commands/read_cex.md)

读取与当前网络配套的反例，本例用 write_cex -a 生成匹配的见证格式，省略 -a 时回读失败。

![载入已保存的轨迹 → 重放寄存器更新 → 核对失败帧 · 反例指定初始状态和各拍的主输入。重放 bug.blif 时请保持输入与寄存器的排列顺序。](../figures/read_cex.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`bmc`](bmc.md) → [`write_cex`](write_cex.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
bmc -F 4
write_cex -a witness.cex
read_cex witness.cex
print_status
```

生成文件 · `witness.cex`

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
Counter-example verification succeeded.
Status = 1  Frames = 2   CEX: Po =   0  Frame =   2  FF = 2  PI = 1  Bit =       5  1s =       2 (66.67 %)
```

## 工作原理

本例用相同的寄存器次序和输入位序重放，确认第 0 个输出在第 2 帧为 1。

反例记录初始状态与逐帧输入。按原转移关系重放后，指定输出应在报告帧触发。

## 参数

```text
read_cex [-ch] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换读取后检查 | 是 |
| `-x` | 读取未知位 x 用于验证 | 否 |
| `-h` | 显示命令摘要 | — |

## 易错点

输入或寄存器重排后先恢复对应关系。反例格式、位序和帧号都影响重放。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L129) · [`IoCommandReadCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L948)

处理函数中出现的符号 · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1002) · [`Bmc_CexCareVerify`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1005) · [`Bmc_CexCareVerifyAnyPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1009) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1010) · [`Abc_CexFreeP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1013)

[`write_cex`](write_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`bmc`](bmc.md) · [术语表](../glossary.md)
