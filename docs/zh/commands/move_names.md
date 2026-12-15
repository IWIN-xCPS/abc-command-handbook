# `move_names`

[English](../../en/commands/move_names.md)

从另一网络移植输入、输出和锁存器名称。数量匹配只说明能配对，还要核对位序。

![参考网络的端口名 → 按顺序配对接口 → 移植端口和锁存器名称](../figures/move_names.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
move_names examples/flows/and.blif
print_stats
```

输出示例

```text
and2                          : i/o =    2/    1  lat =    0  and =      1  lev =  1
```

## 工作原理

示例移植后仍显示网络名 `and2`。用 `print_io` 检查各端口名称，网络标题不能反映引脚是否已改名。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
move_names [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L136) · [`Abc_CommandMoveNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2243)

处理函数中出现的符号 · [`Abc_NtkMoveNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2245) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2272)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [术语表](../glossary.md)
