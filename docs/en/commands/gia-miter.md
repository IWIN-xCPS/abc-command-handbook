# `&miter`

[简体中文](../../zh/commands/gia-miter.md)

Build a difference circuit by comparing corresponding outputs of the GIA and another AIGER design. A separate proof determines whether a difference can reach one.

![Compare two copies → XOR cancels equal signals → One constant output · The sample compares the design with its own export. Equal functions cancel at XOR, leaving a constant-zero output.](../figures/gia-miter.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&write orig.aig
&miter orig.aig
&ps
```

Output files · `orig.aig`

Example output

```text
miter    : i/o =      2/      1  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## How it works

The example XORs the circuit with a freshly saved copy. XOR of identical signals simplifies to zero, leaving one difference output and `and = 0`.

A typical combinational miter compares paired outputs and ORs their differences. Any assignment activating that signal distinguishes the two designs.

## Options

```text
&miter [-I num] [-dsptxyzcvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the number of last PIs to replicate | 0 |
| `-d` | toggle creating dual-output miter | no |
| `-s` | toggle creating sequential miter | no |
| `-p` | toggle creating pair-wise miter | no |
| `-t` | toggle XORing POs of dual-output miter | no |
| `-x` | toggle XORing POs of two-word miter | no |
| `-y` | toggle convering two-word miter into dual-output miter | no |
| `-z` | toggle ordering sides of the dual-output miter | no |
| `-c` | toggle duplicating AIG with the care set | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check name and position matching. Implication rules out differences in only one direction. Equivalence requires both.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L118) · [`Abc_CommandAbc9Miter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2144)

Symbols in the handler · [`Gia_ManPairWiseMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2146) · [`Gia_ManDupWithCare`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2147) · [`Gia_ManTransformMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2239) · [`Gia_ManTransformMiter2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2244) · [`Gia_ManTransformDualOutput`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2249)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [Glossary](../glossary.md)
