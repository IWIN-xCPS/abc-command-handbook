# `rec_dump3`

[简体中文](../../zh/commands/rec_dump3.md)

Write recorded subgraphs as an AIGER library or request text or binary truth tables when only functions are needed.

![Recorded subgraphs → Normalize implementations → AIGER or truth tables](../figures/rec_dump3.svg)

## When to use

Before running the example · [`rec_start3`](rec_start3.md) → [`read`](read.md) → [`strash`](strash.md) → [`rec_add3`](rec_add3.md)

## Quick start

```abc
rec_start3 -K 6
read examples/pilot.blif
strash
rec_add3
rec_dump3 sample.aig
rec_stop3
```

Output files · `sample.aig`

Example output

```text
File name is not given on the command line. Starting a new record.
Before normalizing: Library has 23 classes and 29 AIG subgraphs with 74 AND nodes.
After normalizing:  Library has 23 classes and 28 AIG subgraphs with 73 AND nodes.
Normalization runtime =     0.00 sec
```

## How it works

Normalization reduces 29 subgraphs to 28 and 74 ANDs to 73 while preserving all 23 classes. It removes an alternative structure without losing a function class.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
rec_dump3 [-abh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggles dumping TTs into an ASCII file | no |
| `-b` | toggles dumping TTs into a binary file | no |
| `-h` | print the command usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L122) · [`Abc_CommandRecDump3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1982)

Symbols in the handler · [`Abc_NtkRecDumpTt3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1984) · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2010) · [`Abc_NtkRecGetGia3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2031) · [`Gia_AigerWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2042)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
