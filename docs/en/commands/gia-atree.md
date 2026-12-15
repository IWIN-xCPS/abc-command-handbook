# `&atree`

[简体中文](../../zh/commands/gia-atree.md)

Trace adder trees back from outputs. Extra observation outputs can expose arithmetic structure in the resulting graph.

![Output bits → Trace sums and carries → Adder tree structure · In a full adder the sum keeps the current bit weight. The carry contributes twice that weight.](../figures/gia-atree.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/adder8.blif
strash
&get
&atree -v
&ps
```

Example output

```text
AIG nodes = 72.  Cuts = 308.  Cuts/Node = 4.28.  Ints/Node = 21.49.
Adders = 56.  Total cuts = 104.  Hashed cuts = 48.  Hashed/Adders = 0.86.
Collected 8 boxes.
…
On top of 9 COs, created 0 new adder outputs.
adder8   : i/o =     17/      9  and =      72  lev =   18 (  11.78)  mem = 0.00 MB
```

## How it works

The example reports `Detected 8 FAs/HAs` and zero new adder outputs. Recognizing existing adders is separate from exposing additional signals.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
&atree [-ecvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-e` | toggles adding extra outputs | no |
| `-c` | toggles duplicating complete AIG | no |
| `-v` | toggles printing verbose information | no |
| `-w` | **No effect.** Does not add diagnostic output. | — |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L76) · [`Abc_CommandAbc9ATree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L342)

Symbols in the handler · [`Gia_PolynCoreDetectTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L344) · [`Abc_CommandAbc9Esop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L372)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
