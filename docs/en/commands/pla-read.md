# `|read`

[简体中文](../../zh/commands/pla-read.md)

Read a PLA file into the dedicated two-level cover manager.

![PLA input file → Parse product terms → Dedicated PLA workspace](../figures/pla-read.svg)

## When to use

Use read_pla when an ordinary logic network is needed.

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

After the read, `|ps` shows three cubes. Use `read_pla` to load the same file into the ordinary network.

A PLA describes two-level logic using input cubes and output masks. A cube with free literals can cover several minterms.

## Options

```text
|read [-vh] <file_name>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Distinguish free input literals from output don’t-cares. Check the declared cover type and output phase.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L59) · [`Abc_CommandReadPla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L111)

Symbols in the handler · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L141) · [`Extra_FileNameExtension`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L149) · [`Pla_ReadPla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L150) · [`Pla_AbcUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L156)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
