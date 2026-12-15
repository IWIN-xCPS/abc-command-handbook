# `lutcasdec`

[English](../../en/commands/lutcasdec.md)

将单输出 AIG 分解成有限级 LUT 级联。可控制级间直连轨道数和共享变量数量。

![单输出 AIG → 限定 M 级、每级 K 个引脚 → 通过级间信号连接 LUT · 每级有四个引脚时，从第二级起都要用一个引脚接收前级信号，还剩三个可接新输入。](../figures/lutcasdec.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`cone`](cone.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
cone -O 0
strash
lutcasdec -K 4 -M 3
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    1  lat =    0  nd =     3  edge =     10  cube =     3  lev = 3
```

## 工作原理

示例每级容纳四个输入，后两级各留一个端口接上一级。三级合计最多接收 `4 + 3 + 3 = 10` 个不同输入，足以容纳八输入的 `match`。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
lutcasdec [-KMRCSIZNGB <num>] [-F <file>] [-gmlxdvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 每个 LUT 的输入数 | 6 |
| `-M <num>` | 最大延迟（按级数计） | 8 |
| `-R <num>` | 级间直连线数量（轨数） | 1 |
| `-S <num>` | 随机选择绑定集使用的种子 | 0 |
| `-C <num>` | 每级共享的变量数 | 2 |
| `-I <num>` | 搜索解时的迭代次数 | 10 |
| `-Z <num>` | 控制分解尝试次数的数值 | 5 |
| `-N <num>` | 支撑变量数（仅适用于真值表文件） | unused |
| `-G <num>` | 要考虑的变量组数 | 0 |
| `-B <num>` | 用作绑定集的最佳变量组数 | 0 |
| `-F <file>` | 存放十六进制真值表的文本文件，每行一张表 | — |
| `-g` | 切换是否按给定参数生成随机级联 | 否 |
| `-m` | 切换是否打印列多重度统计 | 否 |
| `-l` | 切换是否打印层数统计 | 否 |
| `-x` | 切换是否使用扩展级联分解 | 否 |
| `-d` | 切换是否将不可分解函数导出到文件 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换附加详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L98) · [`Abc_CommandLutCasDec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L795)

处理函数中出现的符号 · [`Abc_NtkLutCascadeGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L797) · [`Abc_NtkLutCascadeOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L798) · [`Abc_NtkLutCascadeFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L799)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`cone`](cone.md) · [术语表](../glossary.md)
