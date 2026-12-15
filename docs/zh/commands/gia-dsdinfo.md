# `&dsdinfo`

[English](../../en/commands/gia-dsdinfo.md)

针对一个输入检查不相交支撑分解关系。矩阵路径要求单输出图，先抽取目标输出的逻辑锥。

![单输出逻辑锥 → 选定一个输入 → 查看支撑集关系](../figures/gia-dsdinfo.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&cone`](gia-cone.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&cone -O 0
&dsdinfo -V 0
```

输出示例

```text
     :    0   1   2   3   4   5   6   7
   0 :
   1 :            .   .   .   .   .   .
…
   6 :                                .
   7 :
```

## 工作原理

`-V 0` 固定要考察的变量，所以上三角只列出其余变量的配对。`.` 表示化简后对应的检查输出恒为 0，`+` 表示未化成 0。

不相交支持分解尝试把函数拆成依赖互不重叠的输入集合的子函数。不能继续拆分的部分可能保留为整体。

## 参数

```text
&dsdinfo [-V num] [-drvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-V num` | 输入变量序号，从 0 开始 | -1 |
| `-d` | 切换是否显示不相交支撑分解（DSD）结构 | 否 |
| `-a` | 源码 · 切换全部条目模式 | — |
| `-r` | 切换是否递归求余因子以获得完整 DSD | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对支持集和变量顺序。不同结构表示仍可能实现同一函数。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L172) · [`Abc_CommandAbc9DsdInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5355)

处理函数中出现的符号 · [`Gia_ManPrintDsdMatrix`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5357) · [`Gia_ManCheckDsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5358) · [`Gia_ManRecurDsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5359) · [`Gia_ManDupCofactorVar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5413)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`read`](read.md) · [`&get`](gia-get.md) · [`&cone`](gia-cone.md) · [术语表](../glossary.md)
