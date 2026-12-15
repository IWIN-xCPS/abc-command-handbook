# `rec_merge3`

[简体中文](../../zh/commands/rec_merge3.md)

Merge another AIGER library into active LMS storage and inspect statistics before exporting.

![Additional AIGER library → Match the input count → Merge into active LMS store](../figures/rec_merge3.svg)

## When to use

Before running the example · [`rec_start3`](rec_start3.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
rec_start3 base.aig
rec_merge3 extra.aig
rec_ps3
```

## How it works

The incoming library must match the active library’s input count. For a six-input base, choose another six-input library and inspect class and subgraph counts with `rec_ps3` after merging.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
rec_merge3 [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-d` | Source · Listed in the parser string without a matching operation. Avoid this flag | — |
| `-h` | print the command usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L123) · [`Abc_CommandRecMerge3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2066)

Symbols in the handler · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2087) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2110) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2116) · [`Abc_NtkRecLibMerge3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2123)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [Glossary](../glossary.md)
