# `supercl`

[简体中文](../../zh/commands/supercl.md)

Prepare alternative logic structures so the LUT mapper has more ways to partition a circuit.

![LUT width 4, cut limit 8 → Check candidate levels → Process aborts in this case](../figures/supercl.svg)

## When to use

For a related task, see [`if`](if.md).

## Quick start

This command can stop ABC. Save your design and avoid trying it in your current session.

## How it works

`-K` sets LUT width and `-N` limits cut width. At `-K 4 -N 8`, the level check in `Abc_NodeLutMap` in `abcLut.c` aborts the process. For ordinary LUT mapping use `if -K 4`.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the number of LUT inputs | 4 |
| `-N num` | the max size of the cut | 10 |
| `-h` | print the command usage | — |
| `-v` | **Help only**. toggles verbose output | yes |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L102) · [`Abc_CommandSuperChoiceLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1337) · [Backend and limitations](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcLut.c#L214)

Symbols in the handler · [`Abc_NtkSuperChoiceLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1344) · [`Abc_NtkToLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1401)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [Glossary](../glossary.md)
