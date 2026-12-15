# `glitch`

[English](../../en/commands/glitch.md)

通过随机仿真估算毛刺在正常翻转之外增加的信号变化。输入活动概率会影响估计。

![随机输入翻转 → 仿真额外翻转次数 → 毛刺开销百分比](../figures/glitch.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
glitch -N 100
```

输出示例

```text
Glitching adds    0.01 % of signal transitions, compared to switching.
```

## 工作原理

`-N 100` 指仿真向量数，`-P` 指输入平均多少周期变化一次。示例的 `0.01 %` 是相对于正常翻转的额外变化比例，不能直接当成功耗增幅。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
glitch [-NP <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 随机仿真向量数（0 < num < 1000000） | 4000 |
| `-P <num>` | 输入平均每隔多少个周期改变一次取值 | 8 |
| `-v` | 切换优化摘要输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L76) · [`Abc_CommandGlitch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L457)

处理函数中出现的符号 · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L512) · [`Abc_NtkMfsTotalGlitching`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L513)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`if`](if.md) · [术语表](../glossary.md)
