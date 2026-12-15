# `addpi`

[English](../../en/commands/addpi.md)

网络没有主输入时补一个占位输入。已有输入的网络保持原接口。

![无主输入 → 补一个占位输入 → 一个主输入](../figures/addpi.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md)

## 快速上手

```abc
read_truth 0
addpi
print_stats
```

输出示例

```text
ex                            : i/o =    1/    1  lat =    0  nd =     1  edge =      0  cube =     0  lev = 0
```

## 工作原理

常量 0 的例子中，`i/o = 1/1` 但 `edge = 0`。新增端口存在，常量输出却不依赖它。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
addpi [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L120) · [`Abc_CommandAddPi`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L899)

处理函数中出现的符号 · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L925) · [`Abc_NtkCreatePi`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L926) · [`Abc_ObjAssignName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L927) · [`Abc_NtkOrderCisCos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L928)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read_truth`](read_truth.md) · [术语表](../glossary.md)
