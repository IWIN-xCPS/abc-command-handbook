# `kcs`

[English](../../en/commands/kcs.md)

用 k-Liveness 将活性验证转成对重复访问次数的逐步检查，关注各个 k 值下的证明状态。

![设定访问次数上限 k → 检查重复访问 → 必要时增大 k](../figures/kcs.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read liveness.aig
kcs
```

## 工作原理

启用 `-c` 时，命令通过 `csSafetyInvar_` 前缀识别约束输出。重命名端口可能影响识别。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
kcs [-cmgCh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 进行带约束验证，查找名称以 csSafetyInvar_ 开头的主输出 | — |
| `-m` | 查找单调信号 | — |
| `-C` | 使用已发现的单调信号进行验证 | — |
| `-g` | 使用用户提供的屏障进行验证，查找名称以 csLevel1Stabil_ 开头的主输出 | — |
| `-h` | 显示用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L115) · [`Abc_CommandCS_kLiveness`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L525)

处理函数中出现的符号 · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L592) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L593) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L659)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [术语表](../glossary.md)
