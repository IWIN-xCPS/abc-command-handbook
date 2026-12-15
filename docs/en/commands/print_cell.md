# `print_cell`

[简体中文](../../zh/commands/print_cell.md)

Inspect the IF cell library loaded by `read_cell` to verify the cell descriptions available for matching.

![IF library entry → Count input pins → Compare listed delays](../figures/print_cell.svg)

## When to use

Before running the example · [`read_cell`](read_cell.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_cell target.cell
print_cell
```

## How it works

Compare `Inputs` with the number of `Delays` shown. The printer stops at the first nonpositive delay, so check the source for zero entries if some pins appear missing.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
print_cell [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles enabling of verbose output | yes |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L65) · [`If_CommandPrintCell`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L349)

Symbols in the handler · [`If_LibCellPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L382)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read_cell`](read_cell.md) · [Glossary](../glossary.md)
