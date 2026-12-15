# `&bsfind`

[简体中文](../../zh/commands/gia-bsfind.md)

Use simulation and refinement to select a bound set for multi-output decomposition and identify inputs to group in a LUT.

![Multi-output function → Refine sets by simulation → Bound variables for a LUT](../figures/gia-bsfind.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&bsfind -K 4 -B 4 -I 2
```

Example output

```text
The best Myu 6 was found after considering 12 bound-sets in 2 iterations.  Time =     0.00 sec
```

## How it works

`Myu` measures how many distinct residual functions arise from bound-variable assignments. The best estimate here is 6 after 12 candidate sets in two rounds.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&bsfind [-WKBI num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the number of simulation words to use | 256 |
| `-K num` | the number of bound-set variables (LUT size) | 6 |
| `-B num` | the number of best bound-sets to consider | 20 |
| `-I num` | the number of refinement iterations to perform | 10 |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L90) · [`Abc_CommandAbc9BsFind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1247)

Symbols in the handler · [`Gia_ManBsFindBest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1249) · [`Abc_CommandAbc9MulFind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1311)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
