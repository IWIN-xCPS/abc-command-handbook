# `&satclp`

[English](../../en/commands/gia-satclp.md)

尝试用 SAT 求解器把多层逻辑整理成输出函数。

## 何时用

想试试相近的操作，可以看 [`collapse`](collapse.md)。

## 快速上手

这个命令可能导致 ABC 退出，请先保存设计并避免在当前会话试跑。

## 工作原理

折叠尝试用求解得到的输入覆盖表示输出。内部断言会中止进程，无法当作求解结论。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 单个输出的乘积项之和（SOP）规模上限 | 1000 |
| `-L num` | 单次 SAT 调用允许的冲突数 | 1000000 |
| `-c` | 切换规范化不可约乘积项之和（ISOP）计算 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L167) · [`Abc_CommandAbc9SatClp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4900)

处理函数中出现的符号 · [`Bmc_CollapseOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4902)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [术语表](../glossary.md)
