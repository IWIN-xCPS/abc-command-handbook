# `inter`

[English](../../en/commands/inter.md)

构造覆盖一集且避开零集的插值电路。省略文件时，默认把当前网络和它的补集配成两侧。

![一集与零集 → 覆盖一集且避开零集 → 插值函数](../figures/inter.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`write_blif`](write_blif.md)

## 快速上手

```abc
read examples/flows/and.blif
strash -i
write_blif off.blif
inter examples/flows/and.blif off.blif
print_stats
```

生成文件 · `off.blif`

输出示例

```text
gate                          : i/o =    2/    1  lat =    0  and =      1  lev =  1
```

## 工作原理

例中用 `strash -i` 构造与门的补集。两集合恰好互补，因此插值结果在全体输入上都必须等于原与门。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
inter [-rvh] <onset.blif> <offset.blif>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-r` | 切换是否将插值式计算为关系 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L143) · [`Abc_CommandInter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2981)

处理函数中出现的符号 · [`Abc_NtkInter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2989) · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3015) · [`Abc_ObjXorFaninC`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3023)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`write_blif`](write_blif.md) · [术语表](../glossary.md)
