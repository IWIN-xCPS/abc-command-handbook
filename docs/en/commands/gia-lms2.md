# `&lms2`

[简体中文](../../zh/commands/gia-lms2.md)

Iterate over weighted cuts at critical roots until depth stops improving. Bound percentage node growth per pass with `-A`.

![Critical roots → Evaluate weighted cuts → Track depth and node growth](../figures/gia-lms2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&lms2 -v
&ps
```

Example output

```text
LMS2 input recovery: 20 -> 20 gates; level 7 -> 7; time 0.000 s.
LMS2 iteration 1: 20 gates, 7 levels.
LMS: using built-in generated library (673080 bytes); exact winner cache enabled.
…
LMS2: 20 -> 19 ANDs; level 7 -> 4; 4 iterations; time 0.106 s.
pilot    : i/o =     10/      3  and =      19  lev =    4 (   4.00)  mem = 0.00 MB
```

## How it works

The four passes end at depths 6, 5, 4 and 4. The last pass targets three levels but finds no feasible replacement, so four passes save three levels.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&lms2 [-ADKCNE <num>] [-xavh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A <num>` | maximum node growth per pass in percent; -1 = unlimited | -1 |
| `-D <num>` | stop reducing depth at this bound; -1 = saturation | -1 |
| `-K <num>` | maximum cut size for delay and recovery (4 to 16) | 8 |
| `-C <num>` | cuts per critical root (2 to 256); helpers start at 8 | 32 |
| `-N <num>` | maximum gates in a local recipe (0 to 64) | 12 |
| `-E <num>` | exact area refinement trials; 0 disables | 64 |
| `-x` | toggle native XOR optimization; AND/XOR each cost one gate/level | no |
| `-a` | toggle recovery and wider search after a miss (K >= 12, C >= 128) | no |
| `-v` | toggle optimization, timing, and cache statistics | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L116) · [`Abc_CommandLmsTwo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1752)

Symbols in the handler · [`Lms_TwoPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1793)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
