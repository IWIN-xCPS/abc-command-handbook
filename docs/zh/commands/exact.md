# `exact`

[English](../../en/commands/exact.md)

给出十六进制真值表，用 SAT 从小门数开始搜索实现。

![十六进制 8 只选中输入 11 → 匹配全部四行 → 一个与门即可实现 · 真值表每一位都约束同一个候选电路。最右边的一位对应输入 00。](../figures/exact.svg)

## 何时用

资源限制导致的未决结果不能证明最优。

## 快速上手

```abc
exact 8
print_stats
```

输出示例

```text
exact                         : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     1  lev = 1
```

## 工作原理

十六进制 `8` 对应二进制 `1000`，只有输入 `11` 时输出为 1。示例得到 `nd = 1`、`edge = 2`，恰好是一个两输入与门。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
exact [-DSC <num>] [-A <list>] [-atvh] <truth1> <truth2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-D <num>` | 限制最大深度，设置过低可能导致算法无法终止 | — |
| `-A <list>` | 输入到达时间列表，用逗号分隔 | — |
| `-S <num>` | 搜索起始门数 | 1 |
| `-C <num>` | 冲突次数上限，0 表示关闭此限制 | 400000 |
| `-a` | 切换是否创建 AIG | 否 |
| `-t` | 运行测试集 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L64) · [`Abc_CommandExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L99)

处理函数中出现的符号 · [`Gia_ManFindExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L101) · [`Abc_ExactTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L193) · [`Abc_ExactStoreTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L194) · [`Abc_TtReadHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L213) · [`Abc_NtkFindExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L239)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
