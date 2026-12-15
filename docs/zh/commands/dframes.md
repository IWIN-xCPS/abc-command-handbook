# `dframes`

[English](../../en/commands/dframes.md)

展开时序逻辑并化简，可设置展开前缀长度。指定 `-i` 后首帧使用电路初态。

![用 -i 采用电路初态 → 带前缀帧展开 → 化简后的帧逻辑](../figures/dframes.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
dframes -N 1 -F 3 -i
print_stats
```

输出示例

```text
Mapped =     0.00 sec
Normal =     0.00 sec
pipeline                      : i/o =    3/    3  lat =    0  and =      1  lev =  1
```

## 工作原理

示例请求三帧，其中一帧为前缀。结果 `i/o = 3/3`，说明前缀已包含在总帧数内。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
dframes [-NF <num>] [-ivh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 作为前缀的帧数 | 5 |
| `-F num` | 要展开的时帧数 | 5 |
| `-i` | 切换是否初始化第一帧 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L104) · [`Abc_CommandDFrames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L304)

处理函数中出现的符号 · [`Abc_NtkDarFrames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L313) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L375)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
