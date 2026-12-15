# `&gla_vta`

[English](../../en/commands/gia-gla_vta.md)

将共用的门表扩展成逐帧抽象。入口还会检查会话记录的帧数，仅给 `-F` 可能仍无法转换。

![统一的门级保留表 → 按已知帧数展开 → 每帧一份保留表 · 起初每帧拿到相同的门集合，后续细化可以区分各帧实际需要的门。](../figures/gia-gla_vta.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&gla`](gia-gla.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&gla -F 3
&gla_vta -F 3
&ps
```

输出示例

```text
GLA finished 3 frames and produced a 1-stable abstraction.  Time =     0.03 sec
interlock : i/o =      1/      1  ff =      2  and =       3  lev =    1 (   1.00)  mem = 0.00 MB
Frame   Core   F0   F1   F2   F3 ...
  0 :      6    6
  1 :     12    6    6
  2 :     18    6    6    6
```

## 工作原理

转换成功后，逐帧表替代原门表。若下游仍需固定门表，可用 `&vta_gla` 转换回来。本例 `&ps` 的 `F0`、`F1` 和 `F2` 分别列出三个时间帧中的对象计数。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&gla_vta [-F num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 生成的逐帧抽象包含的时间帧数 | -1 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L109) · [`Abc_CommandAbc9Gla2Vta`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2484)

处理函数中出现的符号 · [`Gia_VtaConvertFromGla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2529)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&gla`](gia-gla.md) · [术语表](../glossary.md)
