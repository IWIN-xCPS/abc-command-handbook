# `&edge`

[简体中文](../../zh/commands/gia-edge.md)

Assign dedicated edges in a LUT network and assess delay. Recovering edges from packing requires packing data.

![Mapped LUT network → Assign dedicated links → Evaluate path delay · A delay target of 2 admits a wiring solution here. At 1 the same instance becomes unsatisfiable.](../figures/gia-edge.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&edge -v
```

Example output

```text
Running SatEdge with starting delay 3 and edge 1 (edge vars 4, total vars 11)
Delay constraints = 10. Edge constraints = 2. Time =     0.00 sec
Solution with delay  3 and     1 edges exists. Conf =        3.  Time =     0.00 sec
Solution with delay  2 and     1 edges exists. Conf =        0.  Time =     0.00 sec
Proved UNSAT for delay 1.  Time =     0.00 sec
```

## How it works

The example finds a feasible assignment at delay 2 and reports `UNSAT` at delay 1. The result applies to that delay target under the current mapping and edge constraints.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&edge [-CDFE num] [-rpomdvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the SAT solver conflict limit (0 = unused) | 0 |
| `-D num` | the upper bound on delay | 0 |
| `-F num` | skip using edge if fanout higher than this | 0 |
| `-E num` | the limit on the number of edges (1 <= num <= 2) | 1 |
| `-r` | toggles using reverse order | no |
| `-p` | toggles deriving edges from packing | no |
| `-o` | toggles using old algorithm | no |
| `-m` | toggles combining edge assignment with mapping | no |
| `-d` | toggles dynamic addition of clauses | yes |
| `-v` | toggles verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L127) · [`Abc_CommandAbc9Edge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5439)

Symbols in the handler · [`Edg_ManAssignEdgeNew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5441) · [`Seg_ManComputeDelay`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5442) · [`Sle_ManExplore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5443) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5525) · [`Gia_ManLutSizeMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5530)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
