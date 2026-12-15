# `agr`

[English](../../en/commands/agr.md)

按布局几何信息自适应地重组组合与反图。可调初始移动步长并比较估算线长。

![已布局组合 AIG → 移动节点并重组 → 估算线长](../figures/agr.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
agr -v
print_stats
```

输出示例

```text
agr: broad RS  roots = 20  nodes 20 -> 20
agr: broad RW  roots = 20  nodes 20 -> 20
agr: broad RF  roots = 20  nodes 20 -> 20
…
agr: nodes 20 -> 19  HPWL 46.248 -> 47.711  time 0.13 sec
pilot                         : i/o =   10/    3  lat =    0  and =     19  lev =  4
```

## 工作原理

看最后一行的全程变化。示例少了一个节点，但 HPWL 从 46.248 增至 47.711，局部压紧步骤的线长收益并未抵消其他变动。

物理估算需要把逻辑对象与位置、连线或负载对应起来。节点重排可能改变这套对应关系。

## 参数

```text
agr [-S <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S <num>` | 初始布局步长，以网格单元宽度计 | 0.28 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对坐标单位和网表版本。外部工具生成的文件应与本次设计配套。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L215) · [`Agr_Command`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L123)

处理函数中出现的符号 · [`Agr_PrintUsage`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L138) · [`Agr_ParsePositive`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L140) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L160) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L170) · [`Agr_SetVerbose`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/agr/agrCommand.cpp#L171)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
