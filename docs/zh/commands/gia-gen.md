# `&gen`

[English](../../en/commands/gia-gen.md)

原本用于生成分层的 LUT 网络。

## 何时用

想试试相近的操作，可以看 [`&genadder`](gia-genadder.md)。

## 快速上手

这个入口暂时无法完成上述操作。

## 工作原理

若只需练习 LUT 映射，可先用 `&genadder -N 8` 生成具体算术电路，再用 `&if -K 4` 映射为四输入 LUT。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A num` | 生成算法 | 0 |
| `-K num` | 每个 LUT 的输入数 | 6 |
| `-N num` | 每层的 LUT 数量 | 256 |
| `-D num` | LUT 层数 | 8 |
| `-L num` | 低于此阈值时进行随机化 | 0 |
| `-B num` | 从指定次数的尝试中选择最佳扇入 | 1 |
| `-M num` | 乘法器类型，1 为阵列式，2 为 Booth | 0 |
| `-x` | 切换是否使用异或门 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L88) · [`Abc_CommandAbc9Gen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2013)

处理函数中出现的符号 · [`Extra_CommandGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2015)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
