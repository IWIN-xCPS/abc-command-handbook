# `read_fins`

[English](../../en/commands/read_fins.md)

为当前网络载入故障列表，按名称匹配输入或内部节点，供故障分析使用。

![故障列表 → 按信号名匹配 → 保存编号和故障类型 · 第一条记录 1 a SA0 表示输入 a 固定为 0。](../figures/read_fins.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

在当前目录创建 `faults.txt`，写入下面两行。

```text
1 a SA0
2 b SA1
```

在 ABC 中读取电路和故障列表。

```text
read examples/pilot.blif
read_fins faults.txt
```

检查输出中是否有 `Finished reading 2 lines`。对映射后的网络，也可用 [`faultclasses -g`](faultclasses.md) 生成匹配的列表。

## 工作原理

每行依次写从 1 开始的连续编号、对象名和故障类型。`SA0` 和 `SA1` 分别表示固定为 0 和固定为 1。ABC 将名字解析为网络中的对象编号，把编号与故障类型成对存入 `vFins`。

## 参数

```text
read_fins [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 启用详细输出 | 否 |
| `-h` | 显示命令摘要 | — |

## 易错点

旧列表会在读取前被清除。确认对象名与当前网络一致，并检查实际读入的行数。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L133) · [`IoCommandReadFins`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1217) · [`Io_ReadFins`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDetect.c#L164)

处理函数中出现的符号 · [`Io_ReadFins`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1219)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [术语表](../glossary.md)
