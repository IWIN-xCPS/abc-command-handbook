# `&sprove`

[English](../../en/commands/gia-sprove.md)

协调多种时序验证策略，适合单一验证引擎在预算内未能决定性质的情形。

![时序性质 → 协调多种证明策略 → 查看综合判定](../figures/gia-sprove.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/flows/bug.blif
strash
&get
&sprove -P 1 -T 5
```

## 工作原理

不同策略可能先化简目标再交给证明引擎。读最终结论时确认每个属性都已解决。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&sprove [-PTUW num] [-C str] [-R file] [-usvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P num` | 并发进程数，范围为 1 到 6 | 6 |
| `-T num` | 第一阶段对原始模型和 scnew 归约模型的证明时限 | 3 |
| `-U num` | 第二阶段对优化后差异电路的证明时限 | 10 |
| `-C str` | 与 -u 合用时传入内部 %ufar 的选项串 | — |
| `-W num` | 后期优化和最终证明时限 | 100 |
| `-R str` | 导出轨迹文件供 &sprove2 重放 | — |
| `-u` | 对字级设计启用并发 UFAR，内部使用 %blast 和 &miter -x | — |
| `-s` | 静默计算，不输出报告 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的日志输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L137) · [`Abc_CommandAbc9SProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4402)

处理函数中出现的符号 · [`Wlc_NtkBitBlast`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4517) · [`Gia_ManTransformMiter2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4531) · [`Cec_GiaProveTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4555)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
