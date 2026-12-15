# `read_pla`

[简体中文](../../zh/commands/read_pla.md)

Turn a PLA cover into logic.

![logic.pla rows → Collect each output column → Two Boolean functions · The first pair of bits is the input pattern. For input 10, output 01 sets only the OR function.](../figures/read_pla.svg)

## When to use

Check whether the listed products describe the on-set, off-set or don't-care set.

Aliases and shortcuts · `rp`

## Quick start

```abc
read_pla examples/lab/logic.pla
print_stats
```

Example output

```text
examples/lab/logic            : i/o =    2/    2  lat =    0  nd =     2  edge =      4  cube =     3  lev = 1
```

## How it works

Collect input cubes asserting each output column. This example yields two inputs and two outputs.

A PLA describes two-level logic using input cubes and output masks. A cube with free literals can cover several minterms.

## Options

```text
read_pla [-zbdxch] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-z` | toggle reading on-set and off-set | on-set |
| `-b` | toggle reading both on-set and off-set as on-set | on-set |
| `-d` | toggle reading both on-set and dc-set as on-set | on-set |
| `-x` | toggle reading Exclusive SOP rather than SOP | no |
| `-c` | toggle network check after reading | yes |
| `-h` | prints the command summary | — |

## Pitfalls

Distinguish free input literals from output don’t-cares. Check the declared cover type and output phase.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L135) · [`IoCommandReadPla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1341)

Symbols in the handler · [`Io_ReadPla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1381) · [`Abc_NtkToLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1387) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1391)

[`sop`](sop.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
