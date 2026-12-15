# `rec_ps3`

[简体中文](../../zh/commands/rec_ps3.md)

Inspect recorded AIG subgraph statistics to see whether new samples have expanded the active LMS library.

![Recorded LMS library → 29 subgraphs in the example → 23 function classes · The 29 subgraphs occupy 23 function classes. At least one function therefore has multiple implementations.](../figures/rec_ps3.svg)

## When to use

Before running the example · [`rec_start3`](rec_start3.md) → [`read`](read.md) → [`strash`](strash.md) → [`rec_add3`](rec_add3.md)

## Quick start

```abc
rec_start3 -K 6
read examples/pilot.blif
strash
rec_add3
rec_ps3
rec_stop3
```

Example output

```text
File name is not given on the command line. Starting a new record.
Library with 6 vars has 23 classes and 29 AIG subgraphs with 74 AND nodes.
Subgraphs tried                             =         97. (100.00 %)
…
Runtime: Other  =     0.00 sec (  0.00 %)
Runtime: TOTAL  =     0.00 sec (100.00 %)
```

## How it works

The example’s 23 classes cover 29 subgraphs, so at least one class has alternatives. The 74 ANDs measure the entire library independently of the current design.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
rec_ps3 [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-p` | Source · Toggle library listing | — |
| `-h` | print the command usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L120) · [`Abc_CommandRecPs3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1888)

Symbols in the handler · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1905) · [`Abc_NtkRecPs3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1910)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
