# `sparsify`

[English](../../en/commands/sparsify.md)

在至多 16 个输入的组合 BDD 网络上抽取部分正负最小项，生成不完全指定函数。示例需先折叠网络，仅用 `bdd` 转换多层网络会使本版异常退出。

![全局 BDD → 抽取值为一和零的行 → 部分指定的开集与关集 · 选中的开集和关集行约束新函数。两组都没选中的行保留为未指定值。](../figures/sparsify.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`collapse`](collapse.md)

## 快速上手

```abc
read examples/pilot.blif
strash
collapse
sparsify -N 20
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    6  lat =    0  nd =     6  edge =     36  bdd  =   116  lev = 1
```

## 工作原理

先用 `collapse` 把输出折叠成单层 BDD 网络。每个原输出对应 `_on` 和 `_off` 两个输出，两者都为 0 的输入组合可自由取值。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
sparsify [-N num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 开集与关集最小项的百分比，取 1 到 100 | 10 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L124) · [`Abc_CommandSparsify`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1426)

处理函数中出现的符号 · [`Abc_NtkSparsify`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1428)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`collapse`](collapse.md) · [术语表](../glossary.md)
