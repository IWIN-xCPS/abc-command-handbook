# `&bmc`

[English](../../en/commands/gia-bmc.md)

展开有限个时帧寻找性质失败的输入序列。若命中，可继续检查会话保存的反例。

![第 0 帧，初态 → 第 1 帧，采样 en → 第 2 帧，错误输出为 1 · 在 bug.blif 中，Q′ = en，R′ = Q。连续两拍输入 1，第 2 帧就会触发 bad = Q ∧ R。](../figures/gia-bmc.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&bmc -F 5
```

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2.  Time =     0.00 sec
```

## 工作原理

`frame 2` 从第 0 帧算起，表示经过两次状态转移后输出 0 可以被置为 1。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&bmc [-SFATK num] [-dscvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S num` | 起始时帧 | 0 |
| `-F num` | 最大时帧数 | 0 |
| `-A num` | 额外展开的时帧数 | 50 |
| `-T num` | 近似超时时间（秒） | 0 |
| `-K num` | 生成 CNF 时的最大割大小 | 6 |
| `-d` | 切换是否导出展开后的时帧 | 否 |
| `-s` | 切换是否对展开后的时帧做综合 | 否 |
| `-c` | 切换是否使用旧版 CNF 生成算法 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换展开过程的信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L140) · [`Abc_CommandAbc9Bmc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4694)

处理函数中出现的符号 · [`Gia_ManBmcPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4802)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
