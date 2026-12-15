# `lutabsorb`

[简体中文](../../zh/commands/lutabsorb.md)

Absorb a shared LUT into its fanouts only when every resulting function fits the target LUT size.

![x = a∧b, f(x,c,d,e) → Expand to a,b,c,d,e → Five inputs exceed K = 4 · Eliminating the node x would expose both a and b. Without simplification the remaining LUT would need one more input than it has.](../figures/lutabsorb.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
lutabsorb -K 4
print_stats
```

Example output

```text
lutabsorb: K=4 M=8 R=1  nodes 7 -> 7 (-0)
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  aig  =    22  lev = 3
```

## How it works

Absorbing `x = ab` into a four-input LUT computing `f(x,c,d,e)` would expose five distinct inputs. Without further simplification, that one user alone prevents absorption.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
lutabsorb [-KMR num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the max LUT size after absorption | 4 |
| `-M num` | the max fanout count of a candidate node | 8 |
| `-R num` | the number of passes | 1 |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L92) · [`Abc_CommandLutAbsorb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L150)

Symbols in the handler · [`Abc_MinInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L155) · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L226) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L231) · [`Abc_NtkLutAbsorb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L235)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
