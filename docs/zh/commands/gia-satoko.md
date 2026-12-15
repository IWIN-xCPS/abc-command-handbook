# `&satoko`

[English](../../en/commands/gia-satoko.md)

用 Satoko 检查当前 GIA 的输出，也可直接给 DIMACS 文件。分拆模式便于定位可满足的输出。

![多输出 GIA → -i 拆分求解目标 → Satoko 增量检查](../figures/gia-satoko.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&satoko -s
```

输出示例

```text
Output      0 : SATISFIABLE    Time =     0.00 sec
Output      1 : SATISFIABLE    Time =     0.00 sec
Output      2 : SATISFIABLE    Time =     0.00 sec
Total time =     0.00 sec
```

## 工作原理

`Output 0` 至 `Output 2` 按原图输出顺序编号。用 `-i` 可将多输出问题拆分并增量求解。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
&satoko [-C num] [-sivh] <file.cnf>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 冲突次数上限 | 0 |
| `-s` | 按输出拆分多输出差异电路 | 否 |
| `-i` | 按输出拆分多输出差异电路并增量求解 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L83) · [`Abc_CommandAbc9Satoko`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1033)

处理函数中出现的符号 · [`Gia_ManSatokoDimacs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1035) · [`Gia_ManSatokoCall`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1036)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
