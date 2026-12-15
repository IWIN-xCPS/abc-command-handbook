# `&kissat`

[English](../../en/commands/gia-kissat.md)

当前 GIA 默认经内置 Kissat 接口求解。直接提供 DIMACS 路径时，程序另行查找外部 Kissat 可执行文件。

![GIA 或 DIMACS 文件 → 分别用内置或外部 Kissat → 查看可满足性判定](../figures/gia-kissat.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&kissat
```

输出示例

```text
CNF stats: Vars =      6. Clauses =       7. Literals =       13. Result: Satisfiable.  Time =     0.00 sec
```

## 工作原理

二输入与门产生了 6 个 CNF 变量、7 条子句。变量总数还包含编码使用的内部信号。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
&kissat [-CT num] [-suckvh] [-A string] <file.cnf>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 冲突次数上限 | 0 |
| `-T num` | 运行时限（秒） | 0 |
| `-A num` | 传递给 Kissat 可执行程序的附加命令行参数字符串 | unused |
| `-s` | 预期问题可满足 | 否 |
| `-u` | 预期问题不可满足 | 否 |
| `-c` | 问题可满足时打印满足赋值 | 否 |
| `-k` | 通过编程接口调用 Kissat | 是 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L85) · [`Abc_CommandAbc9Kissat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1177)

处理函数中出现的符号 · [`Mf_ManDumpCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1179) · [`Gia_ManKissatCall`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1180) · [`Abc_CommandAbc9Satoko`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1249) · [`Mf_ManGenerateCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1255) · [`Cnf_DataFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1262)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
