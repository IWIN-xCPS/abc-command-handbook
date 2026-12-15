# `&gla_shrink`

[English](../../en/commands/gia-gla_shrink.md)

尝试删除现有门级抽象表中的冗余对象。先核对抽象图和计划验证的帧数。

![已有门级抽象表 → 尝试移除一个对象 → 检查对象是否冗余](../figures/gia-gla_shrink.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&gla`](gia-gla.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&gla -F 3
&gla_shrink -F 3
```

输出示例

```text
GLA finished 3 frames and produced a 1-stable abstraction.  Time =     0.03 sec
    0 : Obj =      5   Frame =     0              Time =     0.04 sec
    1 : Obj =      6   Frame =     0              Time =     0.01 sec
Tried = 2.  Removed = 0. (0.00 %)  Time =     0.04 sec
```

## 工作原理

`-T` 是每次检查的秒数预算。收缩可能触发多次检查，因此总耗时可以超过这一数值。本例尝试删除两个对象，`Removed = 0` 表示两个都保留。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&gla_shrink [-FT num] [-psbvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 检查到的最晚时间帧 | 0 |
| `-T num` | 每次调用的超时时间（秒） | 0 |
| `-p` | 切换是否使用 PDR 检查 | 否 |
| `-s` | 切换是否使用 BMC 检查 | 是 |
| `-b` | 切换是否使用 BDD 检查 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L105) · [`Abc_CommandAbc9GlaShrink`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1737)

处理函数中出现的符号 · [`Gia_ManShrinkGla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1800)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&gla`](gia-gla.md) · [术语表](../glossary.md)
