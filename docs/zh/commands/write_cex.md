# `write_cex`

[English](../../en/commands/write_cex.md)

把求解器留下的反例写入文件，便于定位首个输出差异。

![让 SAT 求解与函数为真 → 两个输入都须为 1 → 保存满足见证 · 保存的值是一组满足赋值。读回时要使用与求解时一致的输入顺序。](../figures/write_cex.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md) → [`strash`](strash.md) → [`sat`](sat.md)

## 快速上手

```abc
read_truth 8
strash
sat
write_cex case.cex
```

生成文件 · `case.cex`

输出示例

```text
SATISFIABLE    Time =     0.00 sec
```

## 工作原理

组合 SAT 的见证是一组输入值。时序反例还需要初态和逐帧输入，回读时请使用相配的格式。

反例记录初始状态与逐帧输入。按原转移关系重放后，指定输出应在报告帧触发。

## 参数

```text
write_cex [-snmueocfzvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-s` | 始终给出时序反例，组合电路记为第 0 周期 | 否 |
| `-n` | 将输入名写入文件 | 否 |
| `-m` | 通过省去无关位缩小反例 | 否 |
| `-u` | 用快速 SAT 方法缩小反例 | 否 |
| `-e` | 用高投入 SAT 方法缩小反例 | 否 |
| `-o` | 用旧算法缩小反例 | 否 |
| `-c` | 用三值仿真检查生成的反例 | 否 |
| `-a` | 以 AIGER 1.9 格式打印反例 | 否 |
| `-f` | 打印每个时间帧的触发器值 | 否 |
| `-z` | 切换使用已保存的触发器名 | 否 |
| `-v` | 启用详细输出 | 否 |
| `-h` | 显示帮助信息 | — |
| `-x` | 用 cexinfo 的算法缩小反例 | 否 |
| `-t` | 在 AIGER 1.9 反例中加入扩展头信息 | 否 |

## 易错点

输入或寄存器重排后先恢复对应关系。反例格式、位序和帧号都影响重放。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L160) · [`IoCommandWriteCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3295)

处理函数中出现的符号 · [`Abc_NtkDumpOneCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3404) · [`Abc_ObjName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3438)

[`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`sat`](sat.md) · [术语表](../glossary.md)
