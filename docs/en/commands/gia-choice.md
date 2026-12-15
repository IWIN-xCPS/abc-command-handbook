# `&choice`

[简体中文](../../zh/commands/gia-choice.md)

Retain combinationally equivalent alternatives as choices for a mapper that can exploit them.

![Alternative structures → Prove matching functions → Choices for mapping · Equal functions can have different topologies. Keep alternatives so a later mapper can choose a cheaper cover.](../figures/gia-choice.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&choice
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      39  lev =    6 (   3.67)  mem = 0.00 MB
cst =       0  cls =      6  lit =       6  unused =      37  proof =     0
```

## How it works

Here `cls = 6` counts six classes and retaining alternatives brings the graph to 39 ANDs. The realized cost depends on which nodes the mapper selects.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
&choice [-C num] [-cvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the max number of conflicts at a node | 1000 |
| `-c` | toggle using circuit-based SAT solver | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L129) · [`Abc_CommandAbc9Choice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2796)

Symbols in the handler · [`Cec_ManChcSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2801) · [`Cec_ManChoiceComputation`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2833)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
