# `pathenum`

[简体中文](../../zh/commands/pathenum.md)

Enumerate self-avoiding paths on a square grid.

![Square grid → Never revisit a vertex → Count self-avoiding paths · Follow the highlighted walk from corner to corner. It visits no vertex twice. The count includes shorter legal walks too.](../figures/pathenum.svg)

## When to use

Start small to observe how enumeration cost grows.

## Quick start

```abc
pathenum -N 3
```

Output files · `grid_3x3_e012.aig`

Example output

```text
States =       62   Paths =                       12  Time =     0.00 sec
Finished dumping AIG into file "grid_3x3_e012.aig".
```

## How it works

The statistic `States = 62` counts search states. The path count is `Paths = 12`. This example also exports `grid_3x3_e012.aig`.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
pathenum [-N num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the size of the grid to consider | 4 |
| `-z` | **No effect.** Does not select the ZDD algorithm. | — |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L82) · [`Abc_CommandPathEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1448)

Symbols in the handler · [`Abc_EnumerateFrontierTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1450)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
