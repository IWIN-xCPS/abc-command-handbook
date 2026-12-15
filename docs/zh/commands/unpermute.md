# `unpermute`

[English](../../en/commands/unpermute.md)

恢复最近一次置换前的输入、输出和寄存器顺序，便于与原始设计按位置比对。

![置换过的端口与寄存器 → 应用已存的逆置换 → 恢复原有位置对应关系](../figures/unpermute.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`permute`](permute.md)

## 快速上手

```abc
read examples/pilot.blif
strash
permute -S 3
unpermute
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

恢复顺序需要当前网络保存的逆置换。若出现 `Initial permutation is not available`，端口顺序就没有恢复，即使节点数完全相同。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
unpermute [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L148) · [`Abc_CommandUnpermute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3184)

处理函数中出现的符号 · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3205) · [`Abc_NtkUnpermute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3211)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [`permute`](permute.md) · [术语表](../glossary.md)
