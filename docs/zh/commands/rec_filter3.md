# `rec_filter3`

[English](../../en/commands/rec_filter3.md)

检查或调整已载入 LMS 库针对晚到输入的精确筛选和获胜结构缓存。`-v` 只查看状态。

![晚到输入 → 筛选或复用缓存中的优选解 → -v 查看缓存命中数](../figures/rec_filter3.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -y
rec_filter3 -v
```

输出示例

```text
LMS: using built-in generated library (673080 bytes); exact winner cache enabled.
LMS late-input filtering is enabled.
LMS filtering: 30 queries, 440/1346 candidates visited (67.3% skipped), 0.01 MiB index.
LMS winner cache: 263/293 hits (89.8%), 0 replacements, 0 bypassed, 6.00 MiB.
```

## 工作原理

示例的 `263/293 hits` 统计命中缓存的查询。其余 30 次查询才进入筛选，合计只访问了 1346 个候选中的 440 个。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
rec_filter3 [-c | -d | -v] [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 启用过滤并初始化空的精确最优结构缓存 | — |
| `-d` | 停用过滤与缓存，默认启用精确缓存 | — |
| `-v` | 打印状态和候选统计，保持原有模式 | — |
| `-h` | 显示用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L118) · [`Abc_CommandRecFilter3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1591)

处理函数中出现的符号 · [`Abc_LmsFilterControl3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1593)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&if`](gia-if.md) · [术语表](../glossary.md)
