# `&fla`

[English](../../en/commands/gia-fla.md)

结合寄存器抽象和 PDR2 验证坏输出。先把初态归一为全零，并处理单独的约束输出。

![零初态电路 → 抽象寄存器 → 用 PDR2 检查坏输出](../figures/gia-fla.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&fla -F 3
```

输出示例

```text
FLA completed 2 frames and proved abstraction derived in frame 1.  Time =     0.03 sec
```

## 工作原理

本例的 `completed 2 frames` 记录完成的帧数，`derived in frame 1` 标明被证明的抽象在哪一帧生成。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&fla [-FTCBMKNP <num>] [-prcqiwvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F <num>` | BMC 帧数上限，0 表示不限 | 0 |
| `-T <num>` | 实际经过时间上限（秒），0 表示不限 | 0 |
| `-C <num>` | 每次查询的冲突次数上限，达到上限结束 BMC，0 表示不限 | 0 |
| `-B <num>` | 调用 PDR2 前要求稳定的帧数，配合 -q 时默认为 2 | 0 |
| `-M <num>` | 抽象所用 SAT 模式，0 至 8，含义同 &abs | 2 |
| `-K <num>` | CNF 割大小，0 关闭，允许 3 至 6 个叶节点 | 4 |
| `-N <num>` | 开始紧凑编号 SAT 变量的深度，0 表示关闭 | 0 |
| `-P <num>` | PDR2 模式，0 使用预设调度，1 至 5 为实验模式 | 0 |
| `-p` | 切换基于证明的剪枝 | 是 |
| `-r` | 切换是否从已有寄存器抽象表开始 | 否 |
| `-c` | 切换是否根据 PDR2 的反例细化 | 是 |
| `-q` | 切换并发运行 PDR2，需要 pthreads 和线程局部存储（TLS） | 否 |
| `-i` | 切换是否移除抽象模型中未使用的输入 | 是 |
| `-w` | 切换是否在证明前执行 DRW 改写 | 否 |
| `-v` | 切换是否逐帧输出统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L99) · [`Abc_CommandAbc9Fla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1827)

处理函数中出现的符号 · [`Fla_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1833) · [`Abs_ParSetDefaults`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1834) · [`Gia_ManConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1876) · [`Abs2_ManCheckZeroInit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1881) · [`Gia_ManPerformFla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1887)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
