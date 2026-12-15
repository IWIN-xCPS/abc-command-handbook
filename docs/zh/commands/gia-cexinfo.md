# `&cexinfo`

[English](../../en/commands/gia-cexinfo.md)

结合当前 GIA 分析已保存的反例。先运行能找到失败轨迹的验证命令，期间不要更换电路。

![已保存的反例 → 在原 GIA 上追踪 → 查看失败行为](../figures/gia-cexinfo.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&bmc`](gia-bmc.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&bmc -F 5
&cexinfo
```

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2.  Time =     0.00 sec
Inner states: CEX: Po =   0  Fr =   2  FF = 0  PI = 3  Bit =      9  1 =       5 (55.56 %) 1pi =       2 (66.67 %) 1ppi =       3 (50.00 %)
Implications: CEX: Po =   0  Fr =   2  FF = 0  PI = 3  Bit =      9  1 =       3 (33.33 %) 1pi =       0 ( 0.00 %) 1ppi =       3 (50.00 %)
…
Minimized:    CEX: Po =   0  Fr =   2  FF = 0  PI = 3  Bit =      9  1 =       5 (55.56 %) 1pi =       2 (66.67 %) 1ppi =       3 (50.00 %)
Time =     0.00 sec
```

## 工作原理

先看 `Po` 和 `Fr` 定位失败输出和时帧。随后比较 `Care bits` 与 `Minimized`，观察缩减后还要固定哪些位。

反例记录初始状态与逐帧输入。按原转移关系重放后，指定输出应在报告帧触发。

## 参数

```text
&cexinfo [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-d` | **不生效**。不会启用双输出模式。 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

输入或寄存器重排后先恢复对应关系。反例格式、位序和帧号都影响重放。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L119) · [`Abc_CommandAbc9CexInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2923)

处理函数中出现的符号 · [`Bmc_CexTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2925)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&bmc`](gia-bmc.md) · [术语表](../glossary.md)
