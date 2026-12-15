# `&reachn`

[English](../../en/commands/gia-reachn.md)

用非线性量化调度安排 BDD 运算，尽量控制求后继状态时的中间表示规模。

![转移关系 BDD → 非线性调度量化顺序 → 控制中间结果规模](../figures/gia-reachn.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&reachn -T 2
```

输出示例

```text
The miter is proved unreachable after 1 iterations.  Time =     0.01 sec
```

## 工作原理

示例在一次迭代后报告 `proved unreachable`，说明已排除通往坏状态的路径。仅设置 `-F 1` 限制轮数并不能保证得到同样的证明。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&reachn [-BFT num] [-L file] [-ryzvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-B num` | 启用提示时的 BDD 节点数增量 | 10000000 |
| `-F num` | 可达性计算的最大迭代次数 | 10000000 |
| `-T num` | 近似时间上限，以秒计（0 表示不限） | 0 |
| `-L file` | 日志文件名 | no logging |
| `-r` | 求像前额外重排 BDD 变量 | 是 |
| `-y` | 跳过性质输出检查 | 否 |
| `-z` | 只执行准备阶段，跳过可达性计算 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-w` | 源码 · 切换更详细的诊断 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L129) · [`Abc_CommandAbc9ReachN`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3681)

处理函数中出现的符号 · [`Llb_NonlinCoreReach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3688) · [`Llb_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3691) · [`Gia_ManToAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3775) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3780) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3781)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
