# `fxch`

[English](../../en/commands/fxch.md)

用立方项哈希寻找可共享的除子。可限制新提取的除子数量，观察节点与文字数变化。

![与或式中的立方项 → 哈希查找重复项 → 共享除子节点](../figures/fxch.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`sop`](sop.md)

## 快速上手

```abc
read examples/pilot.blif
sop
fxch
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  cube =    19  lev = 7
```

## 工作原理

如果两个节点都含相同的积项，哈希查找能把相同项归到一起。示例仍为 `nd = 14`、`cube = 19`，可用 `-v` 检查提取过程。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
fxch [-N num] [-vwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 本次运行最多提取的除子数 | unused |
| `-v` | 打印详细信息 | 否 |
| `-w` | 打印附加信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L121) · [`Abc_CommandFxch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1079)

处理函数中出现的符号 · [`Abc_NtkFxchPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1081)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
