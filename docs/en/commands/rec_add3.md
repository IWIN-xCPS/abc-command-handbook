# `rec_add3`

[简体中文](../../zh/commands/rec_add3.md)

Collect subgraphs from local AIG cuts into an active LMS recorder. Repeat at different optimization stages.

![97 candidate subgraphs → Reject 20, then 48 → 29 new library entries · In this run 20 candidates fail the support-size test and 48 duplicate existing structures up to isomorphism.](../figures/rec_add3.svg)

## When to use

Before running the example · [`rec_start3`](rec_start3.md) → [`read`](read.md) → [`strash`](strash.md)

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
Runtime: TOTAL  =     0.00 sec (  0.00 %)
```

## How it works

Of 97 subgraphs tried, 20 fail the support-size filter and 48 are isomorphic, leaving 29 additions. Compare `Subgraphs tried` with `Subgraphs added` to distinguish search effort from library growth.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
rec_add3 [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-g` | Source · Enable `fUseSOPB` | — |
| `-h` | print the command usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L121) · [`Abc_CommandRecAdd3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1931)

Symbols in the handler · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1956) · [`Abc_NtkRecAdd3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1961)

[`rec_start3`](rec_start3.md) · [`rec_ps3`](rec_ps3.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
