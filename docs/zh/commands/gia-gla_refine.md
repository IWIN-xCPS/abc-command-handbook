# `&gla_refine`

[English](../../en/commands/gia-gla_refine.md)

根据当前反例细化门级抽象。

![当前反例轨迹 → 用 -F 选择轨迹后缀 → 细化保留的门集合](../figures/gia-gla_refine.svg)

## 何时用

通过起始帧限定追查范围，检查抽象是否漏掉关键逻辑。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&gla_refine -F 0
```

## 工作原理

`-F` 选择细化后缀的起始帧，`-G` 控制额外尝试的帧数。两者分别控制起点和扩展量。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&gla_refine [-FG num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 后缀细化的起始帧 | 0 |
| `-G num` | 额外尝试的时间帧数 | 0 |
| `-m` | **不生效**。不能用它选择最小割。 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L104) · [`Abc_CommandAbc9GlaRefine`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1650)

处理函数中出现的符号 · [`Gia_ManNewRefine`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1652)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [术语表](../glossary.md)
