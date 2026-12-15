# `&sec`

[English](../../en/commands/gia-sec.md)

比较两个单时钟 HDL 设计的时序行为，或以 -m 检查一个已有的差异电路。

![两个单时钟设计 → 跨周期比较输出 → 证明或失败轨迹](../figures/gia-sec.svg)

## 何时用

先确认已知初始位。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&sec left.v right.v
```

## 工作原理

两份设计的对应输出组成时序差异目标。复位边沿和初始位决定哪些轨迹可以作为见证。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&sec [-M top] [-D define]... [-F extra.v] [-T seconds] [-O trace.txt] [-W trace.vcd] [-R pin=0|1]... [-N edges] [-zpumxvwh] a.v [b.v]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M name` | 源码 · 指定顶层模块 | — |
| `-D define` | 源码 · 添加宏定义，可重复 | — |
| `-F file` | 源码 · 添加 Verilog 源文件 | — |
| `-T` | 求解预算，单位为整秒，不计导入和提取时间，也不限制整个进程的总时长 | — |
| `-O` | 将完整输入、输出和寄存器轨迹保存到新文件，不覆盖已有文件 | — |
| `-W` | 在确认差异后将按周期采样的 VCD 波形写入新文件 | — |
| `-z` | 仅将未指定的初态位设为 0，复位仍是自由输入 | — |
| `-v` | 打印状态对应关系及有限长度的输入、输出和寄存器轨迹 | — |
| `-w` | 输出求解阶段和后端进度统计，可与 -v 合用 | — |
| `-h` | 显示用法 | — |
| `-R` | 让单比特复位引脚有效 -N 个时钟沿（默认 1 个），之后保持无效 | — |
| `-N num` | 源码 · 指定复位边沿数 | — |
| `-p` | 与 -R 合用时假设源状态匹配，要求简单标识符及兼容的打包布局 | — |
| `-u` | 与 -p 合用时允许未匹配的位彼此独立，身份有歧义时仍拒绝 | — |
| `-m` | 源码 · 只读取一份 HDL miter。重复指定仍只读一份 | — |
| `-x` | 与 -m 合用时在证明前逐位比较两个等宽输出字 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1119) · [`Sn_CommandSec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snSec.c#L1333)

处理函数中出现的符号 · [`Sn_IsHdlFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snSec.c#L1397) · [`Sn_ReadVerifyHdl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snSec.c#L1418) · [`Sn_DesignExtractSeqGiaOptions`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snSec.c#L1421) · [`Sn_SecPairOutputWords`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snSec.c#L1427) · [`Sn_SecZeroReference`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snSec.c#L1431)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [术语表](../glossary.md)
