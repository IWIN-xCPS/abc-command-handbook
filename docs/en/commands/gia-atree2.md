# `&atree2`

[简体中文](../../zh/commands/gia-atree2.md)

Profile XORs, adders and regions grouped by bit weight. Export JSON to compare recognition across design revisions.

![Arithmetic network → Group by bit weight → XOR and adder counts · All 72 ANDs in this adder are covered by eight recognized full adders.](../figures/gia-atree2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/adder8.blif
strash
&get
&atree2 -J tree.json
```

Output files · `tree.json`

Example output

```text
Arithmetic: XOR2 = 16. XOR3 = 8. XOR2 groups = 8. XOR2 depth = 2. Parity outside cells = 0.
Adders: HA = 0. FA = 8. Regions = 1. Normalizable = 1. Covered ANDs = 72 / 72.
Certified region words = 0. Closure attempts = 0. SAT conflicts = 0. Closure limits = 0.
…
Record limits = 0. Product-leaf limits = 0. Requested stages finished without reported effort limits.
Region boundary reasons: primary_input=17 primary_output=9.
```

## How it works

Here `FA = 8` counts eight full adders. `Covered ANDs = 72 / 72` shows that the recognized regions cover all ANDs in the adder.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
&atree2 [-KTWL <num>] [-J <file>] [-avh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | retained cuts per node, 1..64 | 16 |
| `-T <num>` | runtime limit in seconds, 0 = unlimited | 0 |
| `-W <num>` | arithmetic width limit, 1..65536 | 4096 |
| `-L <num>` | analysis level: 0 regions, 1 words, 2 products, 3 expressions | 3 |
| `-J <file>` | write detailed JSON report | none |
| `-a` | toggle exact output-polynomial/product analysis | no |
| `-v` | toggle reporting every region | no |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L77) · [`Abc_CommandAbc9ATree2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1340)

Symbols in the handler · [`Acec2_SetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1348) · [`Acec2_Analyze`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1375) · [`Acec2_ProfilePolynomial`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1377) · [`Acec2_Print`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1378) · [`Acec2_Free`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1382)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
