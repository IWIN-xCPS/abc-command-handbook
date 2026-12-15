# `&cone`

[English](../../en/commands/gia-cone.md)

按输出区间抽取逻辑锥，默认保留其结构依赖的输入。适合单独检查一组输出。

![选定输出区间 → 沿扇入反向追踪 → 保留所依赖输入的逻辑锥 · 保留 match 和 mux 后，parity 被移除。输入 k 只服务于 parity，因此也被移除。](../figures/gia-cone.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&cone -O 0 -R 2
&ps
```

输出示例

```text
pilot    : i/o =      9/      2  and =      14  lev =    7 (   6.00)  mem = 0.00 MB
```

## 工作原理

`-O 0 -R 2` 留下 `match` 和 `mux`。只有 `parity` 用到的输入 `k` 随之消失，因此 `i/o` 变成 `9/2`。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&cone [-ORPLWC num] [-aecvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-O num` | 首个待抽取主输出的序号 | -1 |
| `-R num` | 要抽取的输出数（可选） | 1 |
| `-P num` | 待抽取的分区编号（可选） | -1 |
| `-L num` | 抽取层级高于此值的逻辑锥（可选） | 0 |
| `-W num` | 抽取落入指定窗口的逻辑锥（可选） | 0 |
| `-C num` | 抽取编号为 num 的单个节点的逻辑锥（可选） | unused |
| `-a` | 切换保留全部组合输入或仅保留结构支撑中的输入 | structural |
| `-e` | 切换是否将各输出分别写入独立文件 | 否 |
| `-c` | 切换是否按组合逻辑抽取逻辑锥 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L165) · [`Abc_CommandAbc9Cone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4489)

处理函数中出现的符号 · [`Abc_Base10Log`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4592) · [`Gia_ManForEachPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4593) · [`Gia_ManDupDfsCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4595) · [`Extra_FileNameGeneric`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4596) · [`Gia_AigerWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4597)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
