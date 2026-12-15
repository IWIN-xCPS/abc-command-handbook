# `absec`

[English](../../en/commands/absec.md)

将时序电路按指定帧数展开后做组合等价检查。

![两个时序设计 → 展开指定帧数 → 检查有限帧内的等价性](../figures/absec.svg)

## 何时用

比较两个文件须加 `-m`，默认模式依赖当前 miter，空会话下可能异常退出。

## 快速上手

```abc
absec -m -F 3 examples/flows/safe.blif examples/flows/safe.blif
```

输出示例

```text
Networks are equivalent.  Time =     0.02 sec
```

## 工作原理

入口只把明确通过的结果记为状态 1，其余求解结果记为 −1。不能从 −1 单独推断已经发现差异。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
absec [-F num] [-mv] <file1> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 使用的时间帧总数 | 2 |
| `-m` | 切换单个差异电路与两个网络的输入方式 | miter |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L111) · [`Abc_CommandAbSec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L800)

处理函数中出现的符号 · [`Abc_NtkDarAbSec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L808) · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L864)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [术语表](../glossary.md)
