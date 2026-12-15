# `&fx`

[简体中文](../../zh/commands/gia-fx.md)

Use classical fast extraction to find common factors in a LUT-mapped GIA. Run `&if` first if mapping is absent.

![Two product terms → Extract the divisor ab → Reuse u in both products · Extracting u = ab avoids computing the same product twice. Both consumers still need their own final operation.](../figures/gia-fx.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&fx
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.33)  mem = 0.00 MB
```

## How it works

Terms `abc` and `abd` can share a divisor `ab`. `-M` limits the literal count in a divisor and `-N` limits how many divisors may be extracted.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&fx [-NM <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | max number of divisors to extract during this run | 1000000 |
| `-M <num>` | upper bound on literal count of divisors to extract | 0 |
| `-r` | reversing variable order during ISOP computation | no |
| `-v` | print verbose information | no |
| `-w` | toggle printing additional information | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L159) · [`Abc_CommandAbc9Fx`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4195)

Symbols in the handler · [`Abc_CommandAbc9Shrink`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4249) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4252) · [`Gia_ManPerformFx`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4257)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
