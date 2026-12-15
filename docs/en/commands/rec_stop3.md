# `rec_stop3`

[简体中文](../../zh/commands/rec_stop3.md)

Close the recording session and release subgraph storage. Run `rec_dump3` first to keep the results.

![Export with rec_dump3 first → Stop the recorder → Release subgraph storage](../figures/rec_stop3.svg)

## When to use

Before running the example · [`rec_start3`](rec_start3.md)

## Quick start

```abc
rec_start3 -K 6
rec_stop3
```

Example output

```text
File name is not given on the command line. Starting a new record.
```

## How it works

After stopping, `rec_add3` returns because no recorder is active. To continue accumulating entries, give the previously exported AIGER file to the next `rec_start3`.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
rec_stop3 [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-d` | Source · Listed in the parser string without a matching operation. Avoid this flag | — |
| `-h` | print the command usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L119) · [`Abc_CommandRecStop3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1551)

Symbols in the handler · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1565) · [`Abc_NtkRecStop3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1570)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [Glossary](../glossary.md)
