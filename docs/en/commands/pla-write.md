# `|write`

[简体中文](../../zh/commands/pla-write.md)

Write the PLA workspace's products to a file. Give it an explicit .pla name to identify the format.

![PLA workspace → Serialize product terms → Output .pla file](../figures/pla-write.svg)

## When to use

Before running the example · [`|read`](pla-read.md)

## Quick start

```abc
|read examples/lab/logic.pla
|write copy.pla
```

Output files · `copy.pla`

## How it works

This saves the current cover to `copy.pla`. Compare cube counts with `|read` and `|ps` in a fresh session.

A PLA describes two-level logic using input cubes and output masks. A cube with free literals can cover several minterms.

## Options

```text
|write [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Distinguish free input literals from output don’t-cares. Check the declared cover type and output phase.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L60) · [`Abc_CommandWritePla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L177)

Symbols in the handler · [`Pla_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L179) · [`Extra_FileNameGenericAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L202) · [`Pla_WritePla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L210)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [`|read`](pla-read.md) · [Glossary](../glossary.md)
