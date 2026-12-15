# `rec_collect3`

[English](../../en/commands/rec_collect3.md)

记录六输入 LMS 库选中的函数和输入到达信息。`-r` 开始采样，无开关时指定文件导出。

![六输入 LMS 匹配结果 → 记录函数与到达时间 → 导出样本](../figures/rec_collect3.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -y
rec_collect3 -r
read examples/pilot.blif
strash
&get
&if -y
rec_collect3 samples.txt
```

生成文件 · `samples.txt`

输出示例

```text
LMS: using built-in generated library (673080 bytes); exact winner cache enabled.
LMS: wrote 5 distinct truth/arrival samples.
```

## 工作原理

样本既记录函数，也记录各个输入信号何时到达。同一个函数若有不同的晚到输入，合适的实现也可能不同，示例共写出 5 个不同的样本。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
rec_collect3 [-r | -s] <samples.txt>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-r` | 开始对已载入的六输入库采样或重置采样 | — |
| `-s` | 停止采样，不带开关时写出累计样本 | — |
| `-h` | 显示用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L113) · [`Abc_CommandRecCollect3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1626)

处理函数中出现的符号 · [`Abc_LmsCollectControl3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1628)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&if`](gia-if.md) · [术语表](../glossary.md)
