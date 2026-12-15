# `rec_start3`

[简体中文](../../zh/commands/rec_start3.md)

Start recording AIG subgraphs.

![Choose subgraph input limit → Start or reopen LMS storage → Ready for rec_add3](../figures/rec_start3.svg)

## When to use

Omit the filename for fresh storage or load an existing AIGER library.

## Quick start

```abc
rec_start3 -K 6
read examples/pilot.blif
strash
rec_add3
rec_stop3
```

Example output

```text
File name is not given on the command line. Starting a new record.
```

## How it works

With no filename, `Starting a new record` indicates a fresh recorder. `-K 6` bounds inputs per collected subgraph, so the design itself can have more primary inputs.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
rec_start3 [-K num] [-C num] [-fxvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the largest number of inputs | 6 |
| `-C num` | the max number of cuts used at a node (0 < num < 2^12) | 32 |
| `-f` | toggles recording functions without AIG subgraphs | no |
| `-x` | count recognized three-AND XORs as one gate/level in LMS | no |
| `-v` | toggles additional verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L112) · [`Abc_CommandRecStart3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1423)

Symbols in the handler · [`Abc_NtkRecXorMode3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1425) · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1483) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1508) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1514) · [`Abc_NtkRecStart3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1521)

[`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [Glossary](../glossary.md)
