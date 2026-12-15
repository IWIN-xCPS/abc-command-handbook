# `bms_ps`

[简体中文](../../zh/commands/bms_ps.md)

Inspect the running exact-synthesis manager’s statistics to track recorded optimum implementations.

![Exact synthesis manager → Count solver calls → SAT, UNSAT, UNDEF](../figures/bms_ps.svg)

## When to use

Before running the example · [`bms_start`](bms_start.md)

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

Right after startup, SAT, UNSAT and UNDEF call counts are all zero. UNDEF separately tracks queries left undecided within the budget.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
bms_ps [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L67) · [`Abc_CommandBmsPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L412)

Symbols in the handler · [`Abc_ExactIsRunning`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L414) · [`Abc_ExactStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L415)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [`bms_start`](bms_start.md) · [Glossary](../glossary.md)
