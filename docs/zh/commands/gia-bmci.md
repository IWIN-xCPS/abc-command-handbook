# `&bmci`

[English](../../en/commands/gia-bmci.md)

在已有初始状态分类数组的时序 GIA 上试验有界检查，可切换三值仿真。

![初始状态分类 → 探索有限帧内的轨迹 → 检查候选失败轨迹 · X 表示未知位。缺少初始分类数组时，检查器会在仿真前返回。](../figures/gia-bmci.svg)

## 何时用

普通寄存器图可能缺少该数组。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&bmci -F 5 -W 2
```

## 工作原理

三值仿真用未知值表示尚未确定的位。若日志提示 `Init array is not given`，命令在仿真开始前就已返回。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&bmci [-FWT num] [-svh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 时间帧数 | 1000 |
| `-W num` | 机器字数 | 1000 |
| `-T num` | 全局近似运行时限（秒） | 0 |
| `-s` | 切换是否使用三值仿真 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L148) · [`Abc_CommandAbc9Bmci`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5417)

处理函数中出现的符号 · [`Gia_ManBmciTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5419)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [术语表](../glossary.md)
