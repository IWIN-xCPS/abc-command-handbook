# `fold2`

[English](../../en/commands/fold2.md)

通过另一条实现将约束输出折入时序 AIG。帮助首行误写成 `fold`，实际命令为 `fold2`。

![时序 AIG → 折入已标记的约束 → 性质逻辑纳入约束条件](../figures/fold2.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read constrained.aig
fold2
```

## 工作原理

入口要求时序图中已存在约束。虽然用法行列出 `-c`，该版本的选项分支只处理 `-v` 和 `-h`。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
fold2 [-cvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 源码 · 选项串包含此字母，未见对应操作分支，避免使用 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L90) · [`Abc_CommandFold2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abciUnfold2.c#L124)

处理函数中出现的符号 · [`Abc_NtkDarFold2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abciUnfold2.c#L130) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abciUnfold2.c#L162)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [术语表](../glossary.md)
