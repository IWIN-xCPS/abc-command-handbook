# `print_dsd`

[简体中文](../../zh/commands/print_dsd.md)

Inspect disjoint-support decomposition of a single-output function. Start with a small function before trying recursive cofactoring.

![Truth table 8 → Split independent variables → Read the AND decomposition · In the printed formula (b*a), each child depends on a different input. Disjoint support means that no variable occurs in both children.](../figures/print_dsd.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md)

Aliases and shortcuts · `pd`

## Quick start

```abc
read_truth 8
print_dsd
```

Example output

```text
F = (b*a)
```

## How it works

The example `(b*a)` conjoins two independent inputs. Each variable belongs to a single subtree.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
print_dsd [-pcdh] [-N <num>]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the number of levels to cofactor | 1 |
| `-p` | toggle printing profile | no |
| `-c` | toggle recursive cofactoring | no |
| `-d` | toggle printing decompositions | no |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L117) · [`Abc_CommandPrintDsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1489)

Symbols in the handler · [`Kit_DsdTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1498) · [`Kit_DsdPrintCofactors`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1499) · [`Dau_DecTrySets`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1500) · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1550) · [`Abc_ObjFanin0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1553)

[`read_truth`](read_truth.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
