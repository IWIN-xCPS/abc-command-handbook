# `write_cnf`

[English](../../en/commands/write_cnf.md)

把当前电路的可满足性问题写成 DIMACS CNF 文件，供外部 SAT 求解器使用。

![二输入与门 → 编码可满足性问题 → gate.cnf · 文件头 p cnf 5 5 给出最大变量编号和子句数。5 个子句共含 9 个文字。](../figures/write_cnf.svg)

## 何时用

已有一个组合 [`miter`](miter.md)，需要保存独立的求解实例、核对子句或比较求解器时使用。只想在 ABC 内求解，直接用 [`sat`](sat.md)。标准简写为 `wc`。

## 快速上手

```abc
read examples/flows/and.blif
strash
write_cnf -v gate.cnf
sat
```

`gate.cnf` 的首条非注释行 `p cnf 5 5` 表示变量编号上限为 5，共 5 条子句。日志还报告 9 个文字。后面的 `sat` 针对当前网络返回 `SATISFIABLE`。

```abc
miter -i examples/flows/and.blif examples/flows/or.blif
write_cnf -f -v implication.cnf
sat
```

快速编码生成 5 个变量、7 条子句、15 个文字。`sat` 返回 `UNSATISFIABLE`，说明没有输入能让与门为 1 而或门为 0。

## 工作原理

### 读懂真实文件中的五条子句

DIMACS 用正数表示变量，负数表示取反，0 结束一条子句。将 `gate.cnf` 中的 2、3、4 分别记作 `y,a,b`，前面三行给出一个与门的完整约束。

1. `2 -3 -4 0` 表示 `y ∨ ¬a ∨ ¬b`。两个输入都为真时，输出必须为真。

2. `-2 3 0` 与 `-2 4 0` 分别表示 `¬y ∨ a` 和 `¬y ∨ b`。输出为真要求两个输入都为真。

3. `-5 0` 固定变量 5 为假，`2 0` 要求目标为真。于是 2、3、4 都取真，变量 1 没有出现在子句里，可以任取。

默认路径调用 `Cnf_Derive`，快速路径调用 `Cnf_DeriveFast`。写出前可调整变量极性。编码可引入内部变量或重排编号，不能直接把求解器模型的前几位当作电路输入。

## 参数

`write_cnf [-nfpcvh] <file>`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `<file>` | 必填 | 输出 DIMACS 文件路径。 |
| `-n` | 开 | 默认采用新版 AIG 编码。指定一次切换到旧路径。 |
| `-f` | 关 | 快速 AIG 编码，优先于 `-n`。 |
| `-p` | 关 | 旧路径对逻辑网络使用全部质蕴含项。AIG 输入会关闭此项。 |
| `-c` | 开 | 在新版和快速路径中调整内部变量极性。 |
| `-v` | 关 | 在 CNF 统计之外显示 AIG 统计。 |
| `-h` | — | 打印用法。 |

## 易错点

- 默认和快速路径要求 AIG。优先用单输出组合问题。默认路径对多个输出逐个施加为真约束，而 `sat` 的 AIG 路径只要求至少一个为真。
- 后续 `sat` 不会读回生成的文件。若要独立验证文件，须直接求解 DIMACS 子句。旧路径在无节点或显然无解时可能不生成文件。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L161) · `io.c`
- [命令入口和选项优先级](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2825-L2909) · `io.c`
- [CNF 构造和极性调整](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L2038-L2087) · `abcDar.c`
- [输出单位子句](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/cnf/cnfWrite.c#L372-L390) · `cnfWrite.c`
- [旧路径限制](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteCnf.c#L48-L86) · `ioWriteCnf.c`
