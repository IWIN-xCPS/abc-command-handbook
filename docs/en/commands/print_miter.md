# `print_miter`

[简体中文](../../zh/commands/print_miter.md)

Inspect the current status of miter outputs. Solve any differences that structural simplification leaves unresolved.

![One possible target → Still unresolved → Try a satisfying input · The question mark counts an unresolved output. The AND is true at 11, but finding that witness is a separate solver task.](../figures/print_miter.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md) → [`strash`](strash.md)

Aliases and shortcuts · `pm`

## Quick start

```abc
read_truth 8
strash
print_miter
```

Example output

```text
Miter:  I =     2  N =      1  ? =      1  U =     0  S =     0    0.00 sec
```

## How it works

The question-mark column is one here. One output still needs analysis, for example by a SAT query on its difference function.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
print_miter [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | Source · Toggle `fUseLibrary`. No subsequent use was found | — |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L119) · [`Abc_CommandPrintMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1665)

Symbols in the handler · [`Abc_NtkPrintMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1671)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
