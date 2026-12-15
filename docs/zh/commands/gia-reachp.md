# `&reachp`

[English](../../en/commands/gia-reachp.md)

将状态转移逻辑分区后计算 BDD 可达集。小图可用 `-N 1` 避免默认分区过细。

![状态转移逻辑 → 划分转移关系 → 用 BDD 计算可达集](../figures/gia-reachp.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&reachp -N 1 -T 2
```

输出示例

```text
The miter is proved unreachable after 1 iterations.  Time =     0.00 sec
```

## 工作原理

分区大小上限取与节点数除以 `-N` 的整数商，过小的电路可能得到 0。程序在分区完成后才检查这一步的 `-T` 时限。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&reachp [-NFT num] [-L file] [-rbyzdvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 分区参数（MinVol = nANDs/N/2，MaxVol = nANDs/N） | 5 |
| `-B num` | 源码 · 设置 BDD 规模上限 | — |
| `-F num` | 可达性计算的最大迭代次数 | 10000000 |
| `-T num` | 近似时间上限，以秒计（0 表示不限） | 0 |
| `-L file` | 日志文件名 | no logging |
| `-r` | 求像前额外重排 BDD 变量 | 是 |
| `-b` | 执行后向可达性分析 | 否 |
| `-y` | 跳过性质输出检查 | 否 |
| `-z` | 只执行准备阶段，跳过可达性计算 | 否 |
| `-d` | 将已达状态的 BDD 写入 reached.blif | 否 |
| `-v` | 打印详细信息 | 否 |
| `-w` | 打印附加信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L126) · [`Abc_CommandAbc9ReachP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3529)

处理函数中出现的符号 · [`Llb_ManReachMinCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3536) · [`Llb_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3539) · [`Gia_ManToAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3640) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3645) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3646)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
