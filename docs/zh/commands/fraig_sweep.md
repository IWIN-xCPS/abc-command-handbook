# `fraig_sweep`

[English](../../en/commands/fraig_sweep.md)

对逻辑网络做功能扫描，查找可共用的等价信号。已结构哈希的输入应改用 AIG 归约命令。

![逻辑网络 → 寻找等价信号 → 共用相同功能的节点 · 相同仿真模式只能提示候选，合并需要函数匹配。可用 -w 查看候选类。](../figures/fraig_sweep.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

别名与简写 · `fs`

## 快速上手

```abc
read examples/pilot.blif
fraig_sweep
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  bdd  =    29  lev = 7
```

## 工作原理

`-w` 可显示等价类，帮助区分哪些节点能够合并。示例扫描后仍有 14 个逻辑节点，`bdd = 29` 反映的是节点函数的表示规模。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
fraig_sweep [-evwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-i` | 源码 · 切换 `fUseInv` 设置 | — |
| `-e` | 切换是否使用外部无关条件（EXDC）进行功能扫描 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-w` | 打印等价类信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L110) · [`Abc_CommandFraigSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1254)

处理函数中出现的符号 · [`Abc_NtkFraigSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1262)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
