# `&compare`

[简体中文](../../zh/commands/gia-compare.md)

Compare the structure of two AIG files. Use the default report to locate structural differences and enable functional comparison separately.

![Two AIG files → Match graph structure → Structural differences · This example reads the same file twice. Renaming a signal and changing the topology are different tests.](../figures/gia-compare.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&write orig.aig
&compare orig.aig orig.aig
```

Output files · `orig.aig`

Example output

```text
orig     : i/o =      2/      1  and =       1  lev =    1 (   1.00)  mem = 0.00 MB
orig     : i/o =      2/      1  and =       1  lev =    1 (   1.00)  mem = 0.00 MB
Printing 3 shared levels:
Level =   0. One =      0. Two =      0.  Common =      1.
Level =   1. One =      0. Two =      0.  Common =      1.
Level =   2. One =      0. Two =      0.  Common =      2.
```

## How it works

Both sides read `orig.aig`. Zero counts for `One` and `Two` in the level report indicate no objects unique to either side.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
&compare <file1> <file2> [-fvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-f` | toggle functional comparison | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L127) · [`Abc_CommandAbc9Compare`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3619)

Symbols in the handler · [`Gia_Iso4TestTwo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3621) · [`Gia_ManComparePrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3622) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3650)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [Glossary](../glossary.md)
