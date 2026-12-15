# `&fadds`

[English](../../en/commands/gia-fadds.md)

检测全加器链并用白盒表示，便于后续流程保留进位结构。

![和位与进位逻辑 → 识别全加器链 → 封装为白盒 · 用 -n 检测现有链，或用 -a 构造链。两者均关闭时，示例保留 72 个与节点。](../figures/gia-fadds.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/adder8.blif
strash
&get
&fadds
&ps
```

输出示例

```text
adder8   : i/o =     17/      9  and =      72  lev =   18 (  11.78)  mem = 0.00 MB
```

## 工作原理

自然链检测 `-n` 和人工链构造 `-a` 默认都关闭，因此示例只复制图，读数仍是 72 个 AND、18 层。要识别已有链，可启用 `-n`。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&fadds [-NBSLP num] [-nafxvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 待识别原有全加器链的最小长度 | 3 |
| `-B num` | 全加器模块延迟（按 AND 门延迟的百分比给出） | 0 |
| `-S num` | 人工构造的全加器链的最小长度 | 3 |
| `-L num` | 人工构造的全加器链的最大长度 | 32 |
| `-P num` | 最多识别的人工全加器链数 | 50 |
| `-n` | 切换是否识别原有全加器链 | 否 |
| `-a` | 切换是否识别人工构造的全加器链 | 否 |
| `-f` | 切换是否允许人工链具有外部扇出 | 否 |
| `-x` | 切换是否在人工链中用异或生成扇出 | 否 |
| `-b` | 切换是否在计算延迟时忽略逻辑盒（box） | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L75) · [`Abc_CommandAbc9Fadds`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L200)

处理函数中出现的符号 · [`Gia_ManDupWithNaturalBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L202) · [`Gia_ManDupWithArtificialBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L203) · [`Gia_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L300) · [`Gia_ManTransferTiming`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L301)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
