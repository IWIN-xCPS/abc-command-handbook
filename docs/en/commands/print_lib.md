# `print_lib`

[简体中文](../../zh/commands/print_lib.md)

Inspect cell classes in the current Liberty library. Use `-i` to list only single-input classes when checking inverter and buffer drive options.

![Read a Liberty library → Group equivalent variants → Compare three cost fields · Compare area A, leakage L and delay D within the same function class. Keep the slew and gain settings fixed.](../figures/print_lib.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
print_lib -i
```

## How it works

Compare `A` for area, `L` for leakage and `D` for estimated delay across variants in a class. Keep slew and gain fixed for comparable `D` values.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
print_lib [-SG float] [-ish]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S float` | the slew parameter used to generate the library | 0.00 |
| `-G float` | the gain parameter used to generate the library | 100.00 |
| `-i` | toggle printing invs/bufs only | no |
| `-s` | toggle printing in short format | no |
| `-h` | print the help massage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L107) · [`Scl_CommandPrintLib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L425)

Symbols in the handler · [`Abc_SclPrintCells`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L478)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_lib`](read_lib.md) · [Glossary](../glossary.md)
