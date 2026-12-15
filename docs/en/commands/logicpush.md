# `logicpush`

[简体中文](../../zh/commands/logicpush.md)

Move local computations to reduce structural bias in later mapping. Set the target LUT width with `-K`.

![Neighboring LUT functions → Move local computations → Changed LUT input sets · Moving a computation can change which inputs a neighboring LUT needs, even when no LUT disappears.](../figures/logicpush.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
logicpush -K 4
print_stats
```

Example output

```text
Saved 0 nodes after 1 pushes.
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  cube =    13  lev = 3
```

## How it works

`Saved 0 nodes after 1 pushes` means one relocation produced no immediate node saving. A move can change the input sets of individual LUTs, so evaluate subsequent mapping too.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
logicpush [-K num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | the LUT size used in the mapping | 4 |
| `-v` | toggle printing optimization summary | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L125) · [`Abc_CommandLogicPush`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1506)

Symbols in the handler · [`Abc_NtkOptPush`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1508) · [`Abc_MaxInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1549) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1549) · [`Abc_NtkToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1550)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
