# `rec_gen3`

[English](../../en/commands/rec_gen3.md)

从真值表与到达时间样本生成六输入 LMS 库，规范化去重并保留面积和引脚深度不同的实现。输出文件须不存在。

![真值表与输入到达时间 → 对候选结构去重 → 新的六输入 LMS 库](../figures/rec_gen3.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md) → [`rec_collect3`](rec_collect3.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md) → [`rec_collect3`](rec_collect3.md)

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
rec_gen3 samples.txt new-library.aig
```

生成文件 · `new-library.aig` · `samples.txt`

输出示例

```text
LMS: using built-in generated library (673080 bytes); exact winner cache enabled.
LMS: wrote 5 distinct truth/arrival samples.
LMS: 5 samples, 15 checked candidates, 4 classes, 14 structures, 80 ANDs; 0.41 seconds.
```

## 工作原理

5 个样本产生 15 个待检查候选，最后留下 4 类、14 个结构。一个函数类可以保留多种实现，便于在门数和晚到输入的路径长度之间选择。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
rec_gen3 [-x] <samples.txt> <library.aig>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-x` | 生成与门和异或门的单位代价统计，将异或表示成三个与门 | — |
| `-h` | 显示用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L114) · [`Abc_CommandRecGen3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1829)

处理函数中出现的符号 · [`Lms_LibGenerateXor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1837) · [`Lms_LibGenerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1838)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&if`](gia-if.md) · [`rec_collect3`](rec_collect3.md) · [术语表](../glossary.md)
