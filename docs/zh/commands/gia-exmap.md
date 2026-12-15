# `&exmap`

[English](../../en/commands/gia-exmap.md)

用 SAT 为至多六变量的十六进制真值表搜索实现。

![解码十六进制 6 → 目标为异或 → 按三个节点搜索 · 真值表中间两行输出 1，目标函数是异或。示例搜索三节点实现，需要外部求解器。](../figures/gia-exmap.svg)

## 何时用

需指定节点数，并在运行环境中提供外部求解器 `kadical`。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&exmap -N 3 -T 2 6
```

## 工作原理

一个十六进制数字编码四行真值表，例中的 `6` 即二进制 `0110`，表示两输入异或。`-N 3` 指搜索 3 个节点的实现，函数仍只有两个输入。若 `kadical.exe` 未能启动，程序仍可能打印 `no solution or reached a resource limit`。先查外部求解器的报错。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
&exmap [-NBRCT num] [-S str] [-mfvh] <truth>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 节点数 | 0 |
| `-B num` | 解的规模上限 | 0 |
| `-R num` | 随机数生成器种子 | 0 |
| `-C num` | 冲突次数上限 | 0 |
| `-T num` | 运行时限（秒） | 0 |
| `-S str` | 用户提供的结构指引 | unknown |
| `-m` | 切换是否使用多层基本单元 | 否 |
| `-f` | 切换是否保留中间 CNF 文件 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L81) · [`Abc_CommandAbc9Exmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2551)

处理函数中出现的符号 · [`Mio_IntallSimpleLibrary2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2553) · [`Gia_ManKSatMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2554) · [`Abc_Base2Log`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2651) · [`Abc_TtReadHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2667)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
