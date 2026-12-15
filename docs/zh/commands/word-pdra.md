# `%pdra`

[English](../../en/commands/word-pdra.md)

在字级模型上结合抽象与性质导向可达性分析。先确定要证明的输出，再选择允许抽象的运算。

![性质输出 → 抽象运算 → PDR 可达性检查](../figures/word-pdra.svg)

## 何时用

示例准备步骤 · [`%read`](word-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%read property.v
%pdra -M 16
```

## 工作原理

PDR 尝试用归纳子句排除坏状态。若抽象丢失约束，出现的反例需要回到原始位宽核验。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%pdra [-AMXFIL num] [-abrcdilpqmxstuvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A num` | 纳入抽象的加减法器最小位宽 | 1000000000 |
| `-M num` | 纳入抽象的乘法器最小位宽 | 1000000000 |
| `-X num` | 纳入抽象的多路选择器最小位宽 | 1000000000 |
| `-F num` | 纳入抽象的寄存器最小位宽 | 1000000000 |
| `-I num` | 反例引导抽象细化（CEGAR）的最大迭代次数 | 1000 |
| `-L num` | 每类信号的数量上限 | 1000000000 |
| `-a` | 切换是否带 -nct 运行 pdr | 否 |
| `-b` | 切换基于证明的细化 | 否 |
| `-r` | 切换是否同时采用反例和证明进行细化 | 是 |
| `-c` | 切换对重新载入的轨迹中的子句进行检查 | 是 |
| `-d` | 切换抽象模型构造方法 | 否 |
| `-i` | 切换基于证明的细化是否采用伪主输入（PPI）值 | 否 |
| `-l` | 切换是否载入先前的 PDR 轨迹 | 是 |
| `-p` | 切换推进重新载入的轨迹中的子句 | 否 |
| `-q` | 切换并行运行 bmc3 寻找反例 | 否 |
| `-m` | 切换细化伪主输入的整个最大无扇出锥 | 是 |
| `-s` | 切换用有界模型检查（BMC）缩小抽象模型 | 否 |
| `-t` | 切换在 BMC 缩小抽象模型后从头重启 PDR | 否 |
| `-u` | 切换检查组合逻辑是否不可满足 | 否 |
| `-x` | 切换字级差异电路输出的异或处理 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换 PDR 详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L87) · [`Abc_CommandPdrAbs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L626)

处理函数中出现的符号 · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L628) · [`Wlc_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L631) · [`Abc_CommandCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L759) · [`Wlc_NtkPdrAbs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L762)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
