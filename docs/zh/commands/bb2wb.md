# `bb2wb`

[English](../../en/commands/bb2wb.md)

把黑盒替换成采用与函数的白盒，便于测试完整连接关系。

![黑盒 → 用与逻辑建模 → 可见的测试实现](../figures/bb2wb.svg)

## 何时用

占位逻辑无法保证原模块功能。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
bb2wb blocks.blif placeholder.blif
```

## 工作原理

输入和输出都由文件名指定。若黑盒有两个输入，替代逻辑在 `01` 时输出 0，原黑盒是否如此需另查规格。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
bb2wb [-svh] <file_in> <file_out>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-s` | 切换是否使用时序白盒 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L142) · [`Abc_CommandBb2Wb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2675)

处理函数中出现的符号 · [`Abc_NtkConvertBb2Wb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2677)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [术语表](../glossary.md)
