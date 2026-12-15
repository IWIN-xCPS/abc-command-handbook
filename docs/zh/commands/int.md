# `int`

[English](../../en/commands/int.md)

从不可满足的展开问题提取插值式，逐步近似可达状态以证明安全性质。

![不可满足的展开式 → 用插值式隔开前缀与错误 → 近似可达状态集](../figures/int.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
int -F 4
```

输出示例

```text
Property proved.  Time =     0.02 sec
```

## 工作原理

插值式应包含已考虑的可达状态，同时隔开通往错误的后缀。本例最终给出 `Property proved.`，已达到安全性证明的终止条件。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
int [-CFTK num] [-LI file] [-irtpomcgbqkdvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 单次 SAT 求解的冲突次数上限 | 0 |
| `-F num` | 展开帧数上限 | 0 |
| `-T num` | 每个输出的运行时间上限（秒） | 0 |
| `-K num` | 归纳检查的步数 | 1 |
| `-L file` | 日志文件名 | no logging |
| `-I file` | 导出插值式的文件名 | "invar.aig" |
| `-r` | 切换是否改写展开后的时间帧 | 否 |
| `-t` | 切换是否添加回到初态的转移 | 否 |
| `-p` | 切换是否使用原始的 Pudlák 插值算法 | 否 |
| `-o` | 切换是否使用优化后的 Pudlák 插值算法 | 否 |
| `-m` | 切换是否使用 MiniSat-1.14p（当前仅支持 Windows） | 否 |
| `-c` | 切换归纳包含性检查 | 是 |
| `-g` | 切换 SAT 求解时是否优先考虑全局变量 | 否 |
| `-b` | 切换反向插值，配合 -t 使用 | 否 |
| `-q` | 切换是否在最后两个时间帧使用该性质 | 否 |
| `-k` | 切换是否逐个求解输出 | 否 |
| `-d` | 配合 -k，切换是否将已找到满足赋值的输出置为 0 | 否 |
| `-i` | 切换是否将插值式或不变式写入文件 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L116) · [`Abc_CommandBmcInter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1714)

处理函数中出现的符号 · [`Abc_NtkDarBmcInter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1721) · [`Inter_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1723) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1856) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1882) · [`Abc_NtkCombinePos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1884)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
