# `bms_start`

[简体中文](../../zh/commands/bms_start.md)

Start the manager that records optimum networks and optionally load previous entries from a file.

![New or saved records → Set SAT conflict budget → Active optimum network store](../figures/bms_start.svg)

## When to use

Start recording before trying several synthesis flows so you can retain good candidates.

## Quick start

```abc
bms_start
bms_ps
bms_stop
```

Example output

```text
-------------------------------------------------------------------------------------------------------------------------------
                                    0         1         2         3         4         5         6         7         8     total
-------------------------------------------------------------------------------------------------------------------------------
…
Other     =     0.00 sec (  0.00 %)
ALL       =     0.00 sec (  0.00 %)
```

## How it works

The `-C` setting controls the conflict budget. Run `bms_ps` immediately after startup to inspect the number of loaded records.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
bms_start [-C <num>] [-avwh] [<file>]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C <num>` | the limit on the number of conflicts | 100 |
| `-a` | toggle create AIG | no |
| `-v` | toggle verbose printout | no |
| `-w` | toggle very verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L65) · [`Abc_CommandBmsStart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L278)

Symbols in the handler · [`Abc_ExactIsRunning`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L280) · [`Abc_ExactStart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L281)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [Glossary](../glossary.md)
