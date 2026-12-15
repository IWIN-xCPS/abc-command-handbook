# `rec_embed3`

[English](../../en/commands/rec_embed3.md)

把现有六输入 LMS 库编码为紧凑的 C 初始化数据，供需要内嵌库的构建使用。

![六输入 LMS 库 → 压缩编码子图数据 → 生成可内嵌的 C 初始化数据](../figures/rec_embed3.svg)

## 何时用

本版还可用隐藏开关 `-d` 导出内嵌库。

## 快速上手

```abc
rec_embed3 -d built-in.aig
```

生成文件 · `built-in.aig`

## 工作原理

`-d` 只需给一个输出路径。示例无终端输出，但 `built-in.aig` 的大小为 673080 字节，与 `&if -y` 载入内嵌库时报告的大小一致。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
rec_embed3 [-h] <library.aig> <data.inc>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-d` | 源码 · 解码内嵌库 | — |
| `-h` | 显示用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L117) · [`Abc_CommandRecEmbed3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1859)

处理函数中出现的符号 · [`Lms_BuiltinWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1867) · [`Lms_EmbedWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1868)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [术语表](../glossary.md)
