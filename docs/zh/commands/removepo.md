# `removepo`

[English](../../en/commands/removepo.md)

按从零开始的编号移除已固定为常量的输出。默认检查常量 0，`-z` 改查常量 1。

![pilot 的三个输出 → 把 0 号输出置零 → 删除后重新编号 · 删除后，mux 的编号从 1 变为 0。此前记录的编号现在可能指向另一个函数。](../figures/removepo.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`zeropo`](zeropo.md)

## 快速上手

```abc
read examples/pilot.blif
strash
zeropo -N 0
removepo -N 0
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    2  lat =    0  and =     14  lev =  5
```

## 工作原理

示例先将第 0 个输出置零，随后移除这个端口。最终 `i/o = 10/2`，剩余输出的位置会前移。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
removepo [-N <num>] [-zh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 待删除主输出的编号，从零开始 | -1 |
| `-z` | 切换删除常量 1 输出还是常量 0 输出 | const0 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L118) · [`Abc_CommandRemovePo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L743)

处理函数中出现的符号 · [`Abc_NtkRemovePo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L748)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`zeropo`](zeropo.md) · [术语表](../glossary.md)
