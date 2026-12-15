# `&speedup`

[简体中文](../../zh/commands/gia-speedup.md)

Use critical paths in a LUT mapping to generate alternative AIG structures. The example needs &put and &get -s so that &if accepts the choice representation.

![Mapped critical paths → Build alternative AIG cones → Pass choices to remapping](../figures/gia-speedup.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&speedup
&put
&get -s
&if -K 4
&ps
```

Example output

```text
Warning: Transforming AIG with 1 choice nodes.
pilot    : i/o =     10/      3  and =      22  lev =    5 (   4.67)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    2 (1.67)  mem = 0.00 MB
```

## How it works

This case produces a choice node. Continue through `&put` and `&get -s` and inspect the conversion warning.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
&speedup [-P num] [-N num] [-lvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P <num>` | delay delta defining critical path for library model | 5% |
| `-N <num>` | the max critical path degree for resynthesis (0 < num < 6) | 2 |
| `-l` | toggle using unit- or LUT-library-delay model | unit |
| `-v` | toggle printing optimization summary | no |
| `-w` | toggle printing detailed stats for each node | no |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L139) · [`Abc_CommandAbc9Speedup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3823)

Symbols in the handler · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3885) · [`Gia_ManSpeedup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3891)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&if`](gia-if.md) · [Glossary](../glossary.md)
