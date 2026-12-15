# `read_bench`

[English](../../en/commands/read_bench.md)

解析 BENCH 门级连接关系，载入后核对输入、输出和锁存器数量。

![BENCH 门级描述 → 连接门与锁存器 → 带端口名的网络](../figures/read_bench.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`write_bench`](write_bench.md)

别名与简写 · `rb`

## 快速上手

```abc
read examples/pilot.blif
strash
write_bench case.bench
read_bench case.bench
print_stats
```

生成文件 · `case.bench`

输出示例

```text
case                          : i/o =   10/    3  lat =    0  nd =    20  edge =     40  cube =    20  lev = 7
```

## 工作原理

门级连接被还原为逻辑节点。示例读回 20 个节点，随后可做结构哈希再比较。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
read_bench [-ch] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换读取后的网络检查 | 是 |
| `-h` | 显示命令摘要 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L128) · [`IoCommandReadBench`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L665)

处理函数中出现的符号 · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L692)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [`write_bench`](write_bench.md) · [术语表](../glossary.md)
