# `&fftest`

[English](../../en/commands/gia-fftest.md)

按选定故障模型生成或检查区分向量。组合固定故障与时序延迟故障采用不同模型。

![故障模型 → 比较正常与故障行为 → 寻找区分向量](../figures/gia-fftest.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
&get
&fftest -A 2 patterns.txt
```

## 工作原理

`-A 2` 检查信号固定为 0 或 1 时能否在输出观察到差异。命令末尾的 `patterns.txt` 按读模式打开，需事先准备好测试向量。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&fftest [-ATNK num] [-kbsfcdeunvh] <file> [-GF file] [-S str]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A num` | 为所有门选择故障模型 | 0 |
| `-T num` | 设置近似运行时限（秒） | 0 |
| `-N num` | 指定在哪次迭代检查已固定的参数 | 0 |
| `-K num` | 设置基数约束（num > 0） | unused |
| `-S str` | 描述故障模型的字符串（可选） | — |
| `-G file` | 参考模型文件名（可选） | — |
| `-F file` | BLIF 格式的故障模型文件名（可选） | — |
| `-k` | 切换非严格基数约束，将 n = K 放宽为 n ≤ K | 否 |
| `-b` | 切换单故障测试（等效于 -K 1） | 否 |
| `-s` | 切换是否以全 0 和全 1 向量开始测试 | 否 |
| `-f` | 在 -A 1 和 -S str 模式下切换是否只考虑寄存器输入端故障 | 否 |
| `-c` | 切换是否检查不可测故障 | 否 |
| `-d` | 切换是否将测试向量写入 &lt;file>_tests.txt | 否 |
| `-e` | 切换是否导出成对的测试向量（仅延迟故障） | 否 |
| `-u` | 切换是否将不可测故障写入 &lt;file>_untest.txt | 否 |
| `-n` | 切换是否导出给定测试集未检出的故障 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L120) · [`Abc_CommandAbc9FFTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2976)

处理函数中出现的符号 · [`Gia_ParFfSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2978) · [`Gia_ManFaultTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2979) · [`Extra_FileNameExtension`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3100) · [`Gia_DeriveFormula`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3102) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3103)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
