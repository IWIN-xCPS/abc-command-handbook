# `iresyn`

[English](../../en/commands/iresyn.md)

在结构哈希网络上运行 Ivy 组合重综合。可切换层级保护并对照规模与深度。

![哈希 AIG → Ivy 重综合 → 比较与节点数和层数](../figures/iresyn.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
iresyn
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  4
```

## 工作原理

本例从 7 层降至 4 层，仍有 20 个 AND。与相同起点只做一次 `irw` 的 7 层对照，可观察多步重综合对深度的影响。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
iresyn [-lvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 切换是否保持逻辑层数 | 是 |
| `-z` | 源码 · 选项串包含此字母，未见对应操作分支，避免使用 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L120) · [`Abc_CommandIResyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1846)

处理函数中出现的符号 · [`Abc_NtkIvyResyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1850)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [术语表](../glossary.md)
