# `rec_gen3`

[简体中文](../../zh/commands/rec_gen3.md)

Build a six-input LMS library from truth tables and arrivals. Canonicalize, deduplicate and retain area and pin-depth alternatives in a new file.

![Truth tables and arrivals → Deduplicate candidates → New six-input LMS library](../figures/rec_gen3.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md) → [`rec_collect3`](rec_collect3.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md) → [`rec_collect3`](rec_collect3.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -y
rec_collect3 -r
read examples/pilot.blif
strash
&get
&if -y
rec_collect3 samples.txt
rec_gen3 samples.txt new-library.aig
```

Output files · `new-library.aig` · `samples.txt`

Example output

```text
LMS: using built-in generated library (673080 bytes); exact winner cache enabled.
LMS: wrote 5 distinct truth/arrival samples.
LMS: 5 samples, 15 checked candidates, 4 classes, 14 structures, 80 ANDs; 0.41 seconds.
```

## How it works

Five samples yield 15 checked candidates and ultimately 14 structures in 4 classes. A function class can retain several ways to trade gate count against path length from late inputs.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
rec_gen3 [-x] <samples.txt> <library.aig>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-x` | generate unit AND/XOR profiles, written as three-AND XOR patterns | — |
| `-h` | Show usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L114) · [`Abc_CommandRecGen3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1829)

Symbols in the handler · [`Lms_LibGenerateXor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1837) · [`Lms_LibGenerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1838)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&if`](gia-if.md) · [`rec_collect3`](rec_collect3.md) · [Glossary](../glossary.md)
