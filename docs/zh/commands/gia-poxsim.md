# `&poxsim`

[English](../../en/commands/gia-poxsim.md)

在多输出时序比较电路上跨帧传播未知值 X，检查哪些输出仍受未确定信号影响。

![未知值 X → 跨时帧传播 → 定位受影响的输出](../figures/gia-poxsim.svg)

## 何时用

示例准备步骤 · [`&read`](gia-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read properties.aig
&poxsim -F 4
```

## 工作原理

寄存器从 0 开始，每帧主输入都取 X。程序记录各输出第一次变成 X 的帧，所有输出都出现过 X 时即可提前停止。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&poxsim [-F num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 时间帧数 | 1000 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L123) · [`Abc_CommandAbc9PoXsim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3459)

处理函数中出现的符号 · [`Gia_ManPoXSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3461) · [`Abc_CommandAbc9Bmci`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3490)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`&read`](gia-read.md) · [术语表](../glossary.md)
