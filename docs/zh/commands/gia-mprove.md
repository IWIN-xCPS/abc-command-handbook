# `&mprove`

[English](../../en/commands/gia-mprove.md)

对多个时序性质调度不同证明引擎，按输出保存状态与反例。单个输出超时不代表其他输出也未决。

![时序性质 → 调度多个证明引擎 → 分输出记录状态](../figures/gia-mprove.svg)

## 何时用

示例准备步骤 · [`&read`](gia-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read properties.aig
&mprove -T 5
```

## 工作原理

`-T` 给整次运行分配秒数，`-H` 单独限制每个输出且以毫秒计。例如 `-T 5 -H 500` 给每个输出的额度是半秒。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&mprove [-TLMGH num] [-sdvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T num` | 全局近似运行时限（秒） | 30 |
| `-L num` | 近似局部运行时间上限，以秒计 | 2 |
| `-M num` | 局部运行时间上限的增长百分比 | 100 |
| `-G num` | 近似间隔时间上限，以秒计 | 0 |
| `-H num` | 每个输出的超时时间，以毫秒计 | 0 |
| `-s` | 切换组合逻辑综合 | 否 |
| `-d` | 切换将不变式写入文件 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换额外的详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L135) · [`Abc_CommandAbc9MultiProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4042)

处理函数中出现的符号 · [`Gia_ManMultiProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4044)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`&read`](gia-read.md) · [术语表](../glossary.md)
