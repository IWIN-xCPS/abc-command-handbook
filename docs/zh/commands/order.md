# `order`

[English](../../en/commands/order.md)

为组合输入计算静态变量顺序，或从文件读取指定次序，用于控制后续 BDD 构造。

![组合输入 → 计算或读入顺序 → BDD 的变量次序](../figures/order.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
order -v
```

## 工作原理

省略文件名时由 `Abc_NtkFindCiOrder` 搜索次序，提供文件时则应用指定次序。示例没有打印排列，不能从静默输出推断变量未变。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
order [-rvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-r` | 切换是否逆序排列 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L126) · [`Abc_CommandOrder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1378)

处理函数中出现的符号 · [`Abc_NtkImplementCiOrder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1386) · [`Abc_NtkFindCiOrder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1387)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
