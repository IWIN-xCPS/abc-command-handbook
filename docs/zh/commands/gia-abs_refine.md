# `&abs_refine`

[English](../../en/commands/gia-abs_refine.md)

用抽象模型的反例定位需要恢复的寄存器。

![抽象模型上的反例 → 定位缺失的依赖关系 → 恢复选定寄存器](../figures/gia-abs_refine.svg)

## 何时用

要求当前原图、抽象表和反例相互对应。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&abs_refine -M 2
```

## 工作原理

`-M 2` 限制本轮最多恢复两个寄存器。命令还会更新求解状态和当前反例，需保留的旧轨迹应先另存。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&abs_refine [-M <num>] [-tsvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M num` | 添加的寄存器数上限，0 表示不启用 | 0 |
| `-t` | 切换尝试四种抽象或一种抽象 | 是 |
| `-s` | 切换路径敏化算法 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L102) · [`Abc_CommandAbc9AbsRefine`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1505)

处理函数中出现的符号 · [`Gia_ManCexAbstractionRefine`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1560)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [术语表](../glossary.md)
