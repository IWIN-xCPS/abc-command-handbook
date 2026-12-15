# `read_blif_mv`

[English](../../en/commands/read_blif_mv.md)

读入多值 BLIF。先核对变量取值域与编码，再比较转换后的二值网络。

![BLIF-MV 变量 → 编码多值取值域 → 二值逻辑网络](../figures/read_blif_mv.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`write_blif_mv`](write_blif_mv.md)

## 快速上手

```abc
read examples/pilot.blif
write_blif_mv case.mv
read_blif_mv case.mv
print_stats
```

生成文件 · `case.mv`

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     23  lev =  7
```

## 工作原理

样例回读时得到 23 个与节点。多值编码和展开方式会影响恢复出的二值结构。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
read_blif_mv [-ch] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换读取后的网络检查 | 是 |
| `-h` | 显示命令摘要 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L127) · [`IoCommandReadBlifMv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L609)

处理函数中出现的符号 · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L636)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`write_blif_mv`](write_blif_mv.md) · [术语表](../glossary.md)
