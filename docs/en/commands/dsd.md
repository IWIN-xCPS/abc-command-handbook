# `dsd`

[简体中文](../../zh/commands/dsd.md)

Split outputs into subfunctions on disjoint input groups. Local mode requires a logic network with BDD functions.

![f = (a∧b) ∨ (c∧d) → Disjoint sets {a,b}, {c,d} → OR the two subfunctions · The two subfunctions share no variables. Their separate input sets are the reason the OR decomposition is disjoint.](../figures/dsd.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
dsd
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     5  edge =     19  bdd  =    21  lev = 2
```

## How it works

On this input `collapse` produces three nodes at one level and global decomposition yields five nodes at two levels. Intermediate nodes let large output functions break into smaller ones.

Disjoint-support decomposition seeks subfunctions over non-overlapping input sets. A component that cannot be decomposed further may remain intact.

## Options

```text
dsd [-grvpsh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-g` | toggle DSD of global and local functions | global |
| `-r` | toggle recursive DSD/MUX and simple DSD | simple DSD |
| `-v` | prints DSD statistics and runtime | no |
| `-p` | prints DSD structure to the standard output | no |
| `-s` | use short PI names when printing DSD structure | no |
| `-h` | print the command usage | — |

## Pitfalls

Check support and variable order. Different structures can implement the same function.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L123) · [`Abc_CommandDisjoint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1306)

Symbols in the handler · [`Abc_NtkDsdGlobal`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1311) · [`Abc_NtkDsdLocal`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1312) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1361)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`read`](read.md) · [Glossary](../glossary.md)
