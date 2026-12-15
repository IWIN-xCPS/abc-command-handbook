# `&synch2`

[简体中文](../../zh/commands/gia-synch2.md)

Derive choices from alternative synthesis results so a later mapper can use different local boundaries.

![Alternative synthesis runs → Gather structural choices → Offer new cut boundaries](../figures/gia-synch2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&synch2
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      39  lev =    7 (   3.67)  mem = 0.00 MB  ch =    5
cst =       0  cls =      4  lit =       5  unused =      40  proof =     0
```

## How it works

The example shows `ch = 5` and 39 ANDs including alternatives. Judge cost after mapping selects among them.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
&synch2 [-WCSKR num] [-frvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the max number of simulation words | 8 |
| `-C num` | the max number of conflicts at a node | 100 |
| `-S num` | the max number of SAT variables | 5000 |
| `-K num` | the target LUT size for downstream mapping | 6 |
| `-R num` | the delay relaxation ratio (num >= 0) | 20 |
| `-f` | toggle using lighter logic synthesis | no |
| `-r` | toggle skipping choices with redundant support | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L133) · [`Abc_CommandAbc9Synch2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3813)

Symbols in the handler · [`Gia_ManAigSynch2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3815) · [`Dch_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3821) · [`Abc_CommandAbc9Dch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3900)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
