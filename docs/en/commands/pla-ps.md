# `|ps`

[简体中文](../../zh/commands/pla-ps.md)

Report input and output counts, cubes and literals in the PLA workspace to measure cover compression.

![PLA cover → Count product terms → Separate input/output literals](../figures/pla-ps.svg)

## When to use

Before running the example · [`|read`](pla-read.md)

## Quick start

```abc
|read examples/lab/logic.pla
|ps
```

Example output

```text
logic            :  In =   2  Out =   2  Cube =       3  LitIn =       6  LitOut =       4  Div =     0
```

## How it works

Here `LitIn = 6` counts input literals and `LitOut = 4` counts output literals. A cube can contribute to several outputs.

A PLA describes two-level logic using input cubes and output masks. A cube with free literals can cover several minterms.

## Options

```text
|ps [-madvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-m` | **No effect.** Does not list multipliers. | — |
| `-a` | **No effect.** Does not list adders. | — |
| `-d` | **No effect.** Does not print distribution statistics. | — |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Distinguish free input literals from output don’t-cares. Check the declared cover type and output phase.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L61) · [`Abc_CommandPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L232)

Symbols in the handler · [`Pla_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L234) · [`Pla_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L267)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [`|read`](pla-read.md) · [Glossary](../glossary.md)
