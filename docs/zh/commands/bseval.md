# `bseval`

[English](../../en/commands/bseval.md)

对十六进制真值表评估绑定变量集的分解效果。

![四输入与真值表 8000 → 固定其中两个变量 → 两类列函数 0 和 a∧b](../figures/bseval.svg)

## 何时用

变量数决定表长，绑定集大小另行指定。

## 快速上手

```abc
bseval -I 4 -B 2 8000
```

输出示例

```text
Function: 0x8000
The column multiplicity of the 4-var function with bound-sets of size 2 is 2.
```

## 工作原理

`8000` 是四输入与函数。固定两个变量后只可能留下常量 0 或另外两个变量的与，所以 `column multiplicity` 等于 2。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
bseval [-IBSRM <num>] [-avh] <hex>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 输入变量数 | 0 |
| `-B <num>` | 绑定集变量数 | 0 |
| `-S <num>` | 共享变量数 | 0 |
| `-R <num>` | 要尝试的随机函数数量 | unused |
| `-M <num>` | 随机函数中取值为 1 的最小项数 | unused |
| `-a` | 切换是否尝试指定大小的所有绑定集 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L101) · [`Abc_CommandBsEval`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1201)

处理函数中出现的符号 · [`Abc_BSEvalOneTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1203) · [`Abc_BSEvalBestTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1204) · [`Abc_BSEvalBestGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1205) · [`Abc_Base2Log`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1281) · [`Abc_TtReadHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1303)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
