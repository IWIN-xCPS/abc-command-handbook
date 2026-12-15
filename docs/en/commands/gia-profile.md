# `&profile`

[简体中文](../../zh/commands/gia-profile.md)

Profile recurring gate structures in an AIG. NPN classification requires a prior mapping to LUTs with at most three inputs.

![AIG logic → Classify gate structures → Pattern frequencies](../figures/gia-profile.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&profile
```

Example output

```text
Showing TFI/node/TFO structures that appear more than 0 times.
     0 :      8 : Weight =     7  First obj =    12 :     iPI   iAND         ->   AND  ->  1 x oAND
     1 :      4 : Weight =     4  First obj =     5 :                        ->    PI  ->  2 x oAND
…
    14 :     15 : Weight =     1  First obj =    26 :    iMUX                ->    PO  ->
    15 :     16 : Weight =     1  First obj =    27 :    iXOR                ->    PO  ->
```

## How it works

The row with `First obj = 11` reads left to right as two primary inputs feeding an AND that drives three ANDs. `First obj` identifies one representative of this class.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
&profile [-N num] [-nmavh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | limit on class size to show | 0 |
| `-n` | toggle profiling NPN-classes (for 3-LUT mapped AIGs) | no |
| `-m` | toggle profiling MUX structures | no |
| `-a` | toggle profiling adder structures | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L130) · [`Abc_CommandAbc9MuxProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2731)

Symbols in the handler · [`Gia_ManMuxProfiling`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2733) · [`Gia_ManProfileStructures`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2734) · [`Acec_StatsCollect`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2735) · [`Acec_ManProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2736) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2779)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
