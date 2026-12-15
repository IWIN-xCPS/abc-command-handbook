# `permute`

[English](../../en/commands/permute.md)

随机重排图的接口或节点，用固定种子复现实验。按位置比较前要恢复对应顺序。

![原始端口编号 → 固定种子随机置换 → 数量不变，顺序改变](../figures/permute.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
permute -S 3
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

示例置换后仍有 10 个输入、3 个输出和 20 个与节点。统计量保留不代表每一个编号仍指向原信号。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
permute [-S num] [-iofnxh] [-I filename] [-O filename] [-F filename] [-M filename]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S num` | 生成置换的随机种子，须大于等于 0 且小于 INT_MAX | -1 |
| `-I <filename>` | 可选，指定主输入置换的文件 | — |
| `-O <filename>` | 可选，指定主输出置换的文件 | — |
| `-F <filename>` | 可选，指定寄存器置换的文件 | — |
| `-M <filename>` | 可选，保存内部节点置换结果的文件 | — |
| `-i` | 切换是否重排主输入 | 是 |
| `-o` | 切换是否重排主输出 | 是 |
| `-f` | 切换是否重排触发器 | 是 |
| `-n` | 切换是否为节点生成新的拓扑顺序 | 是 |
| `-x` | 切换是否按扇出数重排输入 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L147) · [`Abc_CommandPermute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3002)

处理函数中出现的符号 · [`Abc_NtkRestrashRandom`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3004) · [`Abc_NtkPermutePiUsingFanout`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3005) · [`Abc_NtkObjNumMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3114) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3146) · [`Abc_NtkPermute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3152)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [术语表](../glossary.md)
