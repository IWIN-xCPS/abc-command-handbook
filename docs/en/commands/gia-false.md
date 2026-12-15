# `&false`

[简体中文](../../zh/commands/gia-false.md)

Check whether logic conditions can sensitize long paths and try to eliminate false paths. Bound the slack range and runtime.

![Long paths → Test path sensitization → Try to remove false paths](../figures/gia-false.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&false -T 1
&ps
```

Example output

```text
Performed 1 attempts and 0 changes.
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

`1 attempts and 0 changes` reports one attempt with no edit. A path is false if propagating a transition along it would require the same signal to be both 0 and 1.

Accumulating path delays estimates arrival time. Slack is required time minus arrival time. Negative slack flags a missed constraint.

## Options

```text
&false [-ST num] [-vwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S num` | maximum slack to identify false paths | 0 |
| `-T num` | approximate runtime limit in seconds | 0 |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing additional information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check time units, loads and constraints. Level count alone does not predict library-based delay.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L109) · [`Abc_CommandAbc9False`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2625)

Symbols in the handler · [`Gia_ManCheckFalse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2627)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
