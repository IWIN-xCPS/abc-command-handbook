# `&dch2`

[简体中文](../../zh/commands/gia-dch2.md)

Build structural choices from fast synthesis snapshots. Two snapshots use optimized graphs and a third includes the input.

![Synthesis snapshots → Match equivalent nodes → Selectable implementations · The 22 ANDs include alternate structures. Only a later mapping tells which structures will actually be implemented.](../figures/gia-dch2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&dch2
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      22  lev =    4 (   3.67)  mem = 0.00 MB  ch =    1
cst =       0  cls =      1  lit =       1  unused =      30  proof =     0
```

## How it works

The reported `ch = 1` indicates a retained choice. The 22 ANDs include alternative logic, so check the LUTs actually used after mapping to assess area.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
&dch2 [-NCS num] [-lvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | number of snapshots, 2 or 3 | 2 |
| `-C num` | primary (same-snapshot) conflict limit | 100 |
| `-S num` | secondary (cross-snapshot) conflict limit | 30 |
| `-l` | toggle preserving synthesis logic levels | yes |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L141) · [`Abc_CommandAbc9Dch2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3919)

Symbols in the handler · [`Gia_ManDch2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3921) · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3957) · [`Gia_ManMuxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3957) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3958) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3958)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
