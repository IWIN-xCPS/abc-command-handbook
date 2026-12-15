# `&gencex`

[English](../../en/commands/gia-gencex.md)

为比较电路的每个输出搜索能使其为 1 的赋值并写到文件。可分别控制仿真和 SAT 搜索。

![比较电路的输出 → 寻找输出为 1 的输入 → 写出反例赋值](../figures/gia-gencex.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&gencex -C 1 -F hits.txt
```

生成文件 · `hits.txt`

输出示例

```text
Information about 3 sat, 0 unsat, and 0 undecided primary outputs was written into file "hits.txt".
```

## 工作原理

`3 sat` 说明三个输出分别找到了置 1 的输入。各输出可能使用不同的向量，不能由此推出有一个向量能让三者同时为 1。

反例记录初始状态与逐帧输入。按原转移关系重放后，指定输出应在报告帧触发。

## 参数

```text
&gencex [-CM num] [-F file] [-stcbvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 满足条件的赋值数量 | 1 |
| `-M num` | 启用 SAT 前的最大仿真次数 | 10 |
| `-F file` | 输出文件名 | cexes.txt |
| `-s` | 切换是否使用反向仿真 | 是 |
| `-t` | 切换是否使用 SAT 求解 | 是 |
| `-c` | 切换是否只输出需指定取值的文字 | 否 |
| `-b` | 切换是否写出 BLIF 文件 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

输入或寄存器重排后先恢复对应关系。反例格式、位序和帧号都影响重放。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L128) · [`Abc_CommandAbc9GenCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3850)

处理函数中出现的符号 · [`Gia_GenerateCexes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3852) · [`Abc_CommandAbc9Bmci`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3921)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
