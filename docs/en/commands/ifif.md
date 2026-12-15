# `ifif`

[简体中文](../../zh/commands/ifif.md)

Evaluate LUT clusters or cascades from existing node boundaries. Maximum fanin must fit the library and wire delay must stay below its pin-plus-wire delays.

![LUTs + wire delays → Evaluate clusters → Identify critical outputs · Outputs at or above 90% of the maximum delay contribute to the critical-output count.](../figures/ifif.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
ifif -N 2 -v
```

Example output

```text
Running mapper into LUT structures with the following parameters:
Pin+Wire: { 1.00 1.00 1.00 1.00 }  Wire 0.50  Degree 2  Type: Cluster
Critical delay  2.50. Critical outputs 33.33 %
```

## How it works

The `Critical outputs` share includes outputs at or above 90% of maximum delay. With a maximum of 2.50, one of three outputs reaches the 2.25 threshold, giving 33.33%.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
ifif [-DNcvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-D float` | wire delay (should be less than the LUT delay) | 0.50 |
| `-N num` | degree of the LUT structure | 0 |
| `-c` | toggles using LUT cascade vs LUT cluster | cluster |
| `-v` | toggles verbose output | no |
| `-w` | toggles very verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L107) · [`Abc_CommandIfif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2379)

Symbols in the handler · [`Abc_NtkPerformIfif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2381) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2453)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
