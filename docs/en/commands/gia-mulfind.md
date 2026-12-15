# `&mulfind`

[简体中文](../../zh/commands/gia-mulfind.md)

Enumerate node cuts to detect multiplier structures. Vary `-C` to see how the cut budget affects recognition.

![AIG nodes → Enumerate cuts per node → Identify multiplier patterns](../figures/gia-mulfind.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/adder8.blif
strash
&get
&mulfind -v
```

Example output

```text
Collected 1 NN functions and 1 NPN functions.  Time =     0.00 sec
Collected 16 NN functions and 384 NPN functions.  Time =     0.00 sec
Collected 16 NN functions and 960 NPN functions.  Time =     0.00 sec
…
Detected nodes by type:  Type0 = 8  Type1 = 0  Type2 = 0  Cut matching time =     0.00 sec
Detected 0 booth and 0 non-booth multipliers.
```

## How it works

For the adder, `Type0 = 8` counts local node matches. Both multiplier counts on the last line are zero, so the local features did not form a complete multiplier.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
&mulfind [-C num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the number of cuts to compute at each node | 8 |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L88) · [`Abc_CommandAbc9MulFind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1117)

Symbols in the handler · [`Gia_ManMulFind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1119)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
