# `zeropo`

[English](../../en/commands/zeropo.md)

把指定输出的驱动信号换成常量 0，保留输出位置。加 `-o` 可改接常量 1。

![选择 pilot 中的 mux → 将 1 号输出置零 → 保留全部三个端口 · 设为常量后可以清除不再使用的逻辑。与 removepo 不同，zeropo 保留输出编号。](../figures/zeropo.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
zeropo -N 1
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     13  lev =  7
```

## 工作原理

示例把编号 1 的 `mux` 输出置零后，端口数仍是 10 入 3 出，与节点从 20 个减为 13 个。只供该输出使用的逻辑已被清除。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
zeropo [-N <num>] [-soh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 要替换的主输出索引，从 0 开始 | -1 |
| `-s` | 移除主输出后清理组合逻辑 | 是 |
| `-o` | 在常量 1 和常量 0 之间切换 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L116) · [`Abc_CommandZeroPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L582)

处理函数中出现的符号 · [`Abc_NtkDropOneOutput`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L588)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
