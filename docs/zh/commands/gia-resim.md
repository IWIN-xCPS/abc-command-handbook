# `&resim`

[English](../../en/commands/gia-resim.md)

沿现有反例重新仿真时序等价类，利用分歧细分候选。先确认反例和候选类数据均已建立，缺少反例时本版可能异常退出。

![已保存的反例 → 对候选信号类重新仿真 → 按分歧细分候选类](../figures/gia-resim.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&equiv`](gia-equiv.md) → [`&int2`](gia-int2.md) → [`print_status`](print_status.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&equiv -s
&int2 -T 2
print_status
&resim -v -F 4
```

输出示例

```text
Performing rounds of random simulation of 20 frames with 100 words.
Random simulation is stopped after 20 rounds.
IMC2: Property disproved.  Time =     0.00 sec
…
cst =       0  cls =      0  lit =       0  unused =       4  proof =     0
Time =     0.00 sec
```

## 工作原理

`-F 4` 表示在反例末尾追加四帧。若 `print_status` 确认反例停在第 2 帧，从第 0 帧起共有 3 + 4 = 7 帧要模拟。

反例记录初始状态与逐帧输入。按原转移关系重放后，指定输出应在报告帧触发。

## 参数

```text
&resim [-F num] [-mvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 额外仿真的时间帧数 | 100 |
| `-m` | 切换比较电路（miter）与一般电路模式 | circuit |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

输入或寄存器重排后先恢复对应关系。反例格式、位序和帧号都影响重放。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L114) · [`Abc_CommandAbc9Resim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2520)

处理函数中出现的符号 · [`Cec_ManSimSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2524) · [`Cec_ManSeqResimulateCounter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2558)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&equiv`](gia-equiv.md) · [`&int2`](gia-int2.md) · [`print_status`](print_status.md) · [术语表](../glossary.md)
