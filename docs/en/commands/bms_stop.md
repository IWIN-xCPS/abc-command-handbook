# `bms_stop`

[简体中文](../../zh/commands/bms_stop.md)

Stop the optimum-network manager. Supply an output filename on shutdown to preserve entries.

![Active manager → Give a path to save entries → Release manager](../figures/bms_stop.svg)

## When to use

Before running the example · [`bms_start`](bms_start.md)

## Quick start

```abc
bms_start
bms_stop
```

## How it works

The handler checks that the manager is running. Stopping a fresh session gives a startup warning that says nothing about files on disk.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
bms_stop [-h] [file]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L66) · [`Abc_CommandBmsStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L356)

Symbols in the handler · [`Abc_ExactIsRunning`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L358) · [`Abc_ExactStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L359)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [`bms_start`](bms_start.md) · [Glossary](../glossary.md)
