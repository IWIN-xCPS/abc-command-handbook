# `&mfs3`

[简体中文](../../zh/commands/gia-mfs3.md)

Reuse a circuit SAT solver to resubstitute LUT inputs within a bounded observability window. LUTs with nine to fifteen inputs stay in place, and larger LUTs prevent the pass from running.

![Local observation window → Reuse circuit SAT solver → Resubstitute LUT inputs](../figures/gia-mfs3.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&mfs3
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## How it works

Set `-W 0` to disable observability don’t-cares. Comparing with the default helps show whether downstream logic masks differences that would otherwise prevent a substitution.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
&mfs3 [-WFDMLCNSR num] [-daesvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | fanout depth in LUT levels, 0 disables ODCs (0..32) | 5 |
| `-F num` | fanout search limit for divisors, 0 unlimited | 30 |
| `-D num` | maximum pivot level, 0 unlimited | 100 |
| `-M num` | maximum divisor cone size, 0 unlimited | 2000 |
| `-L num` | allowed LUT level growth | 0 |
| `-C num` | conflict budget per attempted support, 0 unlimited | 5000 |
| `-N num` | maximum pivots to try, 0 all | 0 |
| `-S num` | maximum side signals in the care table (0..8) | 8 |
| `-R num` | maximum sweeps after the optional area prepass (1..100) | 1 |
| `-d` | toggle fanin removal only | no |
| `-a` | toggle area only versus area and edges | area+edges |
| `-e` | toggle care circuits for windows exceeding -S | no |
| `-s` | toggle skipping the initial area prepass | no |
| `-v` | toggle statistics | no |
| `-h` | print command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L80) · [`Abc_CommandAbc9Mfs3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1289)

Symbols in the handler · [`Sfm_ParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1294) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1334) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1339) · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1339) · [`Gia_ManMuxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1340)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
