# `simsec`

[English](../../en/commands/simsec.md)

利用结构相似性检查两个时序实现的等价性，适合内部仍有大量对应逻辑的设计。

![相似的时序设计 → 利用匹配结构 → 验证时序等价性](../figures/simsec.svg)

## 何时用

两个时序电路仍保留大量相似结构时，用这些相似点帮助比较。

## 快速上手

```abc
simsec -m examples/flows/safe.blif examples/flows/safe.blif
```

输出示例

```text
Performing sequential verification using structural similarity.
interlock       : pi =     1  po =     1  lat =     2  and =       3  lev =   1
interlock       : pi =     1  po =     1  lat =     2  and =       3  lev =   1
…
Miter has 1 outputs. Const0 = 1.  NonConst0 = 0.  Undecided = 0.
Verification successful.  Time =     0.00 sec
```

## 工作原理

默认模式读当前时序 miter，比较两个文件须加 `-m`。若结果为 `UNDECIDED`，说明仍有待验证的差异逻辑，不能据此断言两个电路行为不同。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
simsec [-FD num] [-mcyv] <file1> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 归纳深度上限 | 1 |
| `-D num` | 逻辑岛的扩展距离 | 0 |
| `-c` | 选择部分或完整的信号对应分析 | partial |
| `-y` | 导出使用等价类推测归约后的差异电路 | 否 |
| `-m` | 切换单个差异电路与两个网络的输入方式 | miter |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L112) · [`Abc_CommandSimSec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L907)

处理函数中出现的符号 · [`Abc_NtkDarSimSec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L916) · [`Ssw_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L921) · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L987)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [术语表](../glossary.md)
