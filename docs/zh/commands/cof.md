# `cof`

[English](../../en/commands/cof.md)

把指定输入或逻辑节点固定为 0 或 1，观察该取值下剩余电路的功能。

![f(x,y) = x ∧ y → 固定 x = 1 → f(1,y) = y](../figures/cof.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
cof a 0
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    15  edge =     29  cube =    19  lev = 7
```

## 工作原理

固定 `a=0` 后，八输入与函数 `match` 必为 0。示例的 `nd` 反而增至 15，因为替换本身可以引入常量节点，后续还要化简。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
cof [-h] <node> <const>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L130) · [`Abc_CommandCof`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1805)

处理函数中出现的符号 · [`Abc_NtkFindCi`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1842) · [`Abc_NtkFindNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1844) · [`Abc_ObjReplaceByConstant`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1856)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
