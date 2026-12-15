# `&dsdb`

[简体中文](../../zh/commands/gia-dsdb.md)

Rebalance logic through disjoint-support decomposition for a target LUT size. For local processing choose either a level or a timing window.

![Target LUT size → Decompose disjoint supports → Rebalance logic for LUTs](../figures/gia-dsdb.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&dsdb -K 4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    4 (   4.00)  mem = 0.00 MB
```

## How it works

`-K 4` sets the LUT capacity used during decomposition. The reported `and = 20` and `lev = 4` describe the AIG, so map it first to count actual LUTs.

Disjoint-support decomposition seeks subfunctions over non-overlapping input sets. A component that cannot be decomposed further may remain intact.

## Options

```text
&dsdb [-LWKCR num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-L num` | optimize paths above this level | 0 |
| `-W num` | optimize paths falling into this window | 0 |
| `-K num` | the number of LUT inputs (LUT size) | 6 |
| `-C num` | the number of cuts at a node | 8 |
| `-R num` | the delay relaxation ratio (num >= 0) | 0 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check support and variable order. Different structures can implement the same function.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L162) · [`Abc_CommandAbc9Dsdb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4454)

Symbols in the handler · [`If_DsdManVarNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4542) · [`Gia_ManPerformDsdBalanceWin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4548) · [`Gia_ManPerformDsdBalance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4550)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`read`](read.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
