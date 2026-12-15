# `trim`

[English](../../en/commands/trim.md)

移除常量输出和无扇出的输入。清理后端口数量与编号可能变化。

![从十个输入开始 → 把 match 设为常量 → 裁剪冗余端口 · 本例中 trim 删除常量输出。十个输入仍用于 mux 或 parity，因此输入数量不变。](../figures/trim.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`zeropo`](zeropo.md)

## 快速上手

```abc
read examples/pilot.blif
strash
zeropo -N 0
trim
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    2  lat =    0  and =     14  lev =  5
```

## 工作原理

示例先将第 0 个输出置零，再裁剪。最终 `i/o = 10/2`，说明删去了一个输出，其余两个输出仍用到全部十个输入。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
trim [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N` | 源码 · 选项串包含此字母，未见对应操作分支，避免使用 | — |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L134) · [`Abc_CommandTrim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2121)

处理函数中出现的符号 · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2150) · [`Gia_ManFromAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2151) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2152) · [`Gia_ManDupTrimmed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2154) · [`Gia_ManToAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2157)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [`zeropo`](zeropo.md) · [术语表](../glossary.md)
