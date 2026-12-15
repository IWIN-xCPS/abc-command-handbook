# `&vta_gla`

[English](../../en/commands/gia-vta_gla.md)

将逐帧的门选择合成一份固定门级抽象表，供需要统一结构的流程使用。

![逐帧选择的门集 → 合并各帧所选的门 → 共用一份门级表 · 只在某一帧需要的门也进入共享集合，因此其他帧保留的逻辑可能增多。](../figures/gia-vta_gla.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&vta`](gia-vta.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&vta -F 3
&vta_gla
&ps
```

输出示例

```text
The ratio of abstracted objects is less than 0 % in frame 1.  Time =     0.00 sec
interlock : i/o =      1/      1  ff =      2  and =       3  lev =    1 (   1.00)  mem = 0.00 MB
Gate-level abstraction:  PI = 1  PPI = 0  FF = 2 (66.67 %)  AND = 3 (75.00 %)  Obj = 6 (100.00 %)
```

## 工作原理

转换会清除逐帧的 `vObjClasses`。若还要按原帧追踪保留逻辑，应在转换前记录这些信息。转换后的 `&ps` 输出 `Gate-level abstraction`，其中 `PPI` 表示伪主输入的数量。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&vta_gla [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L108) · [`Abc_CommandAbc9Vta2Gla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2433)

处理函数中出现的符号 · [`Gia_VtaConvertToGla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2461)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&vta`](gia-vta.md) · [术语表](../glossary.md)
