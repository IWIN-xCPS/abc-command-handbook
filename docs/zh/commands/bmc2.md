# `bmc2`

[English](../../en/commands/bmc2.md)

按需展开时序逻辑并检查坏输出。用 `-S` 跳到指定起始帧时，要先确认更早的帧已被检查。

![检查三帧 → 连续两拍令 en 为 1 → 第 2 帧触发 bad · 在 bug.blif 中，q 采样 en，r 采样旧的 q。两个寄存器到第三帧才同时为 1。短期未见错误不能证明安全。](../figures/bmc2.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
bmc2 -F 3
```

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
```

## 工作原理

流水线从 `00` 开始，前两拍输入 1 就依次到达 `10`、`11`。因此 `frame 2` 是第三个采样点。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
bmc2 [-SFTCGD num] [-L file] [-usvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S num` | 起始时间帧 | 0 |
| `-F num` | 时间帧数上限，0 表示不启用 | 0 |
| `-N num` | 源码 · 设置规模上限 `nSizeMax` | — |
| `-T num` | 近似运行时限（秒） | 0 |
| `-C num` | 每个节点的最大冲突次数 | 0 |
| `-G num` | 全局冲突次数上限 | 0 |
| `-D num` | 节点数量增量 | 2000 |
| `-L file` | 日志文件名 | no logging |
| `-r` | 源码 · 切换逻辑重写 | — |
| `-u` | 切换基于结构的或分解 | 否 |
| `-s` | 切换是否使用 Bruno Schmitt 的 Satoko | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L114) · [`Abc_CommandBmc2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1211)

处理函数中出现的符号 · [`Abc_NtkDarBmc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1230) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1381)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
