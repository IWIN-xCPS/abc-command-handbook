# `lutcas`

[简体中文](../../zh/commands/lutcas.md)

Organize mapped LUTs into cascades using logic and direct-connection delays. Existing nodes must fit the chosen capacity.

![Mapped LUTs → Price direct connections → Form LUT cascades · A direct LUT link can reduce modeled delay even if the number of logic levels stays fixed.](../figures/lutcas.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
lutcas -K 4 -M 2 -I 1
print_stats
```

Example output

```text
Delay reduction 150 -> 110 (-26.67 %) is found after iter 0 with 2 edges (8.33 %). Time =     0.00 sec
Cascades: 3=1
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  aig  =    22  lev = 3
```

## How it works

The example selects two direct edges and lowers modeled delay from 150 to 110 while `lev` remains 3. Connection cost can change without changing the LUT depth.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
lutcas [-KMISLWD <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | the number of LUT inputs | 6 |
| `-M <num>` | the maximum number of LUTs in the cascade | 8 |
| `-I <num>` | the number of iterations when looking for a solution | 1000 |
| `-S <num>` | the random seed used to randimize solutions | 0 |
| `-L <num>` | the intrinsic LUT delay | 10 |
| `-W <num>` | the routable wire delay | 30 |
| `-D <num>` | the non-routable wire delay | 3 |
| `-f` | Source · Listed in the parser string without a matching operation. Avoid this flag | — |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L100) · [`Abc_CommandLutCas`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1052)

Symbols in the handler · [`Abc_NtkLutCascadeMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1054) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1160)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
