# `read_plamo`

[简体中文](../../zh/commands/read_plamo.md)

Read a multi-output PLA with input products shared across output columns.

![Three input cubes → One row drives both outputs → Four output literals · Count the ones in the two output columns. Cube 11 contributes two, while 10 and 01 contribute one each.](../figures/read_plamo.svg)

## When to use

Use this reader when several PLA outputs share the same input conditions.

## Quick start

```abc
read_plamo examples/lab/logic.pla
print_stats
```

Example output

```text
Total = 3. Reduced 0 equal and 0 contained cubes. Output lits: 4 -> 4.   Time =     0.00 sec
examples/lab/logic.pla        : i/o =    2/    2  lat =    0  nd =     2  edge =      4  cube =     4  lev = 1
```

## How it works

Look for reductions of equal and contained cubes. Here all three remain and the output literal count stays at four.

A PLA describes two-level logic using input cubes and output masks. A cube with free literals can cover several minterms.

## Options

```text
read_plamo [-mvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-m` | toggle dist-1 merge for cubes with identical outputs | no |
| `-v` | toggle printing verbose information | no |
| `-h` | prints the command summary | — |

## Pitfalls

Distinguish free input literals from output don’t-cares. Check the declared cover type and output phase.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L136) · [`IoCommandReadPlaMo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1431)

Symbols in the handler · [`Mop_ManTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1433)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
