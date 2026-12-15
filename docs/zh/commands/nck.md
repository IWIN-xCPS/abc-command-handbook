# `nck`

[English](../../en/commands/nck.md)

为稳定性分析构造组合信号。某些路径会从标准输入读取参数 k，批处理前应确认交互需求。

![时序设计 → 按提示输入 k → 构造稳定性分析信号](../figures/nck.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read stabilization.aig
nck
```

## 工作原理

代码在需要整数参数时会显示 `Enter parameterizedCombK`。读取失败会报告错误，不能把提示本身当成计算结果。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
nck [-cmgCh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 源码 · 指定安全不变量 | — |
| `-m` | 源码 · 发现单调信号 | — |
| `-C` | 源码 · 选择安全属性和无关集 | — |
| `-g` | 源码 · 使用安全属性和给定的无关集 | — |
| `-h` | 显示用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L87) · [`Abc_CommandNChooseK`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L718)

处理函数中出现的符号 · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L771) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L772) · [`Aig_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L792) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L793) · [`Abc_NtkCreateCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L796)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [术语表](../glossary.md)
