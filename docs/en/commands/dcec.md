# `dcec`

[简体中文](../../zh/commands/dcec.md)

Use the DAR combinational equivalence checker on two designs, or select `-m` for an existing difference circuit.

![Shared input 10 → AND = 0, OR = 1 → Witness of inequivalence](../figures/dcec.svg)

## When to use

Try it as a second combinational equivalence check alongside `cec`.

## Quick start

```abc
dcec examples/flows/and.blif examples/flows/or.blif
```

Example output

```text
Networks are NOT EQUIVALENT.  Time =     0.01 sec
```

## How it works

Input `10` gives 0 for AND and 1 for OR. This single assignment explains the example’s `NOT EQUIVALENT` result.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
dcec [-T num] [-C num] [-I num] [-mpsvh] <file1> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T num` | approximate runtime limit in seconds | 20 |
| `-C num` | limit on the number of conflicts | 10000 |
| `-I num` | limit on the number of clause inspections | 0 |
| `-p` | toggle automatic partitioning | no |
| `-m` | toggle working on two networks or a miter | two networks |
| `-s` | toggle "SAT only" (miter) or "FRAIG + SAT" | FRAIG + SAT |
| `-v` | toggles verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L108) · [`Abc_CommandDCec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1079)

Symbols in the handler · [`Abc_NtkDSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1094) · [`Abc_NtkDarCec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1095) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1177) · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1185)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [Glossary](../glossary.md)
