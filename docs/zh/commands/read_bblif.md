# `read_bblif`

[English](../../en/commands/read_bblif.md)

读入二进制 BLIF，适合与 write_bblif 配对检查网表往返转换。

![二进制 BLIF → 解码逻辑记录 → 可用 write_bblif 写回](../figures/read_bblif.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`write_bblif`](write_bblif.md)

## 快速上手

```abc
read examples/pilot.blif
write_bblif case.bblif
read_bblif case.bblif
print_stats
```

生成文件 · `case.bblif`

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

本例先写再读，恢复的端口为 10 入 3 出。二进制内容应交给对应读取器解析。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
read_bblif [-ch] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换读取后的网络检查 | 是 |
| `-h` | 显示命令摘要 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L125) · [`IoCommandReadBblif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L462)

处理函数中出现的符号 · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L489)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`write_bblif`](write_bblif.md) · [术语表](../glossary.md)
