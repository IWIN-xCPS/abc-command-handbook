# `exact`

[简体中文](../../zh/commands/exact.md)

Supply hexadecimal truth tables to search by SAT from a small gate count.

![Hex 8 selects only input 11 → Match all four rows → One AND fits · Each truth-table bit constrains the same candidate circuit. The bit for input 00 is on the right.](../figures/exact.svg)

## When to use

A resource-limited inconclusive result cannot certify optimality.

## Quick start

```abc
exact 8
print_stats
```

Example output

```text
exact                         : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     1  lev = 1
```

## How it works

Hex `8` is binary `1000`, asserting the output only for input `11`. The result `nd = 1` and `edge = 2` describes a single two-input AND.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
exact [-DSC <num>] [-A <list>] [-atvh] <truth1> <truth2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-D <num>` | constrain maximum depth (if too low, algorithm may not terminate) | — |
| `-A <list>` | input arrival times (comma separated list) | — |
| `-S <num>` | number of start gates in search | 1 |
| `-C <num>` | the limit on the number of conflicts; turn off with 0 | 400000 |
| `-a` | toggle create AIG | no |
| `-t` | run test suite | — |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L64) · [`Abc_CommandExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L99)

Symbols in the handler · [`Gia_ManFindExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L101) · [`Abc_ExactTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L193) · [`Abc_ExactStoreTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L194) · [`Abc_TtReadHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L213) · [`Abc_NtkFindExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L239)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
