# `read_eqn`

[English](../../en/commands/read_eqn.md)

从方程文件恢复组合逻辑，便于核对表达式和端口名。

![带名称的方程 → 解析信号引用 → 组合逻辑](../figures/read_eqn.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`write_eqn`](write_eqn.md)

## 快速上手

```abc
read examples/pilot.blif
write_eqn case.eqn
read_eqn case.eqn
print_stats
```

生成文件 · `case.eqn`

输出示例

```text
case                          : i/o =   10/    3  lat =    0  nd =    14  edge =     29  aig  =    20  lev = 7
```

## 工作原理

左侧名称定义信号，右侧引用决定扇入。样例恢复 14 个逻辑节点。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
read_eqn [-ch] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换读取后的网络检查 | 是 |
| `-h` | 显示命令摘要 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L132) · [`IoCommandReadEqn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1162)

处理函数中出现的符号 · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1189)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`write_eqn`](write_eqn.md) · [术语表](../glossary.md)
