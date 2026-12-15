# `fx2`

[English](../../en/commands/fx2.md)

用加速的单调除子提取流程处理积之和网络。与 `fx` 比较时保持立方项对预算一致。

![与或式中的立方项对 → 用 -P 限制项对数 → 提取单调除子](../figures/fx2.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`sop`](sop.md)

## 快速上手

```abc
read examples/pilot.blif
sop
fx2
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  cube =    19  lev = 7
```

## 工作原理

`-P` 控制何时因立方项对过多而跳过提取。若要用 `-S`、`-D` 分别限制单、双立方项候选，需要先用 `-n` 切到旧算法。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
fx2 [-SDNWMP <num>] [-sdzcnxvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S <num>` | 最多考虑的单立方项除子数 | 20000 |
| `-D <num>` | 最多考虑的双立方项除子数 | 30000 |
| `-N <num>` | 本次运行最多提取的除子数 | 1000000 |
| `-W <num>` | 待提取除子的权重下限 | 0 |
| `-M <num>` | 待提取除子的文字数上限 | 4 |
| `-P <num>` | 立方项对的数量超过此上限时跳过 fx2 | 1000000000 |
| `-s` | 切换是否只使用单立方项除子 | 否 |
| `-d` | 切换是否只使用双立方项除子 | 否 |
| `-z` | 切换是否使用零权重除子 | 否 |
| `-c` | 切换是否在二值情形下使用反函数 | 是 |
| `-n` | 切换是否使用加速版快速提取算法 | 是 |
| `-x` | 切换是否只使用规范除子（AND、XOR、MUX） | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换附加信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L120) · [`Abc_CommandFastExtract2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L941)

处理函数中出现的符号 · [`Abc_NtkFx2Perform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L943) · [`Abc_NtkSetDefaultFxParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L949) · [`Abc_Fx2ReadNumber`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L956) · [`Abc_NtkGetCubePairNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1032) · [`Abc_NtkFastExtract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1042)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
