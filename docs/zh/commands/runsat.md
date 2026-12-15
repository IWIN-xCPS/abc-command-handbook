# `runsat`

[English](../../en/commands/runsat.md)

对 CNF 重复随机化 SAT 求解。

![CNF 实例 → 多轮随机化求解 → 对照求解结果](../figures/runsat.svg)

## 何时用

运行前确认所选外部求解器已安装且可信。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
runsat -k -I 2 examples/lab/tiny.cnf
```

## 工作原理

`-k` 和 `-w` 必须且只能选一个，分别调用 `kissat` 和 `walk`。若只需用内置求解器检查一次同一份 CNF，可用 `&glucose`。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
runsat [-I num] [-kwvh] <cnf_file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 迭代次数 | 10 |
| `-k` | 切换使用 Kissat，可执行文件名为 kissat | 否 |
| `-w` | 切换使用 WalkSat，可执行文件名为 walk | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L74) · [`Abc_CommandRunSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L110)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [术语表](../glossary.md)
