# `&reveng`

[简体中文](../../zh/commands/gia-reveng.md)

Use simulation to compare structural similarity with an AIGER file and locate corresponding signals. Similarity alone cannot establish equivalence.

![GIA and AIGER design → Compare simulation traces → Likely signal matches](../figures/gia-reveng.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md) → [`&b`](gia-b.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&write ref.aig
&b
&reveng ref.aig
```

Output files · `ref.aig`

Example output

```text
Comparing two AIGs using 4 simulation words.
Hierarchical: pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.00)  mem = 0.00 MB
Flat:         ref      : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Simulating 256 patterns through the second (flat) AIG leads to 30 unique objects (100.00 % out of 30). Const0 = 0. Const1 = 0.
Vector has 0 entries: { }
The first (hierarchical) AIG has 20 (66.67 %) matches, 10 (33.33 %) mismatches, including 0 (0.00 %) on the boundary.  Time =     0.00 sec
```

## How it works

The run compares the graphs before and after balancing on 256 patterns. Ten objects are unmatched and none are on the boundary, illustrating how internal signatures can differ even with identical interface behavior.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
&reveng [-W num] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the number of 64-bit words of simulation info | 4 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L128) · [`Abc_CommandAbc9RevEng`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3685)

Symbols in the handler · [`Gia_ManCompareSims`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3687) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3729)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [`&b`](gia-b.md) · [Glossary](../glossary.md)
