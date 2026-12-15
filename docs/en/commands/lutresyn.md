# `lutresyn`

[简体中文](../../zh/commands/lutresyn.md)

Reimplement LUT cones whose internal nodes have no outside users to realize the same function with fewer LUTs.

![Removable LUT cone → Resynthesize its function → Compare LUT costs](../figures/lutresyn.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
lutresyn -K 4
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  aig  =    22  lev = 3
```

## How it works

`-M 2` limits each rebuilt cone to two LUTs. Replacing three removable LUTs with two saves one, while nodes still needed by external users cannot count as savings.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
lutresyn [-KRLMQ num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the max LUT size, 2..6 | 6 |
| `-R num` | the number of passes | 1 |
| `-L num` | the allowed increase of the logic level | 0 |
| `-M num` | the max number of LUTs produced per cone, 1..2 | 2 |
| `-Q num` | the max number of absorbed nodes with fanouts outside the MFFC | 0 |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L93) · [`Abc_CommandLutResyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L268)

Symbols in the handler · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L363) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L371) · [`Abc_NtkLutResyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L374)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
