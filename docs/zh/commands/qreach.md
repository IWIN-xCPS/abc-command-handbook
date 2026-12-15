# `qreach`

[English](../../en/commands/qreach.md)

对组合转移关系反复做像运算，计算不可达状态。输入应为成对的当前和下一状态变量。

![状态转移关系 → 反复求前向像 → 不可达状态](../figures/qreach.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`qrel`](qrel.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
qrel
qreach -I 8
print_stats
```

输出示例

```text
Fixed point is reached!
product                       : i/o =    2/    1  lat =    0  and =      1  lev =  1
```

## 工作原理

`Fixed point is reached!` 表示再做像运算也不会发现新状态。两位互锁电路唯一到不了的组合是 `11`。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
qreach [-I num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 执行像计算的次数 | 256 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L108) · [`Abc_CommandQuaReach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L299)

处理函数中出现的符号 · [`Abc_NtkReachability`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L303) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L339)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`qrel`](qrel.md) · [术语表](../glossary.md)
