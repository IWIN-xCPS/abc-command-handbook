# `&rexwalk`

[English](../../en/commands/gia-rexwalk.md)

模拟正则表达式自动机的多次游走。控制步数和游走次数，检查可能的符号路径。

![自动机状态 → 沿符号转移 → 查看采样的游走路径](../figures/gia-rexwalk.svg)

## 何时用

示例准备步骤 · [`&rex2gia`](gia-rex2gia.md)

## 快速上手

```abc
&rex2gia ab
&rexwalk -S 3 -R 2
```

输出示例

```text
Input variable order: ab
ab!
ab!
```

## 工作原理

示例的两行 `ab!` 各代表一次游走。感叹号标记该步输出为 1，即读入 b 后已匹配表达式。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&rexwalk [-SR] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S num` | 每次游走的步数 | 50 |
| `-R num` | 游走次数 | 5 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L123) · [`Abc_CommandAbc9RexWalk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2127)

处理函数中出现的符号 · [`Gia_ManAutomWalk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2129) · [`Abc_CommandAbc9Show`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2169)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`&rex2gia`](gia-rex2gia.md) · [术语表](../glossary.md)
