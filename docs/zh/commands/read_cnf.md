# `read_cnf`

[English](../../en/commands/read_cnf.md)

从 CNF 文件构造逻辑网络。需要求解可满足性时再调用求解器。

![tiny.cnf 的两个子句 → 每个子句内部取或 → 各子句之间取与 · 变量 1、2 分别表示 a、b。第二个子句要求 b = 1，因此 (a ∨ ¬b) ∧ b 化为 a ∧ b。0 表示子句结束。](../figures/read_cnf.svg)

## 何时用

手里有现成的 CNF，想把子句送入后续流程时使用。

## 快速上手

```abc
read_cnf examples/lab/tiny.cnf
print_stats
```

输出示例

```text
ex                            : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     2  lev = 1
```

## 工作原理

每个子句表示一个析取，将所有子句相与得到整个公式。样例对应一个两输入、单输出网络。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
read_cnf [-mh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-m` | 切换生成多输出网络 | 否 |
| `-h` | 显示命令摘要 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L138) · [`IoCommandReadCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1578)

处理函数中出现的符号 · [`Io_FileReadCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1580) · [`Abc_NtkCreateWithNodes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1620)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [术语表](../glossary.md)
