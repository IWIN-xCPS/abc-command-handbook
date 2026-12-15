# `&sattest`

[简体中文](../../zh/commands/gia-sattest.md)

Exercise on-demand CNF loading to inspect how constraints enter the solver.

![Pending constraints → Load clauses on demand → Observe solver inputs](../figures/gia-sattest.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&sattest
```

Example output

```text
Callbacks = 2.  Loadings = 2.
```

## How it works

Constraints can be loaded when a query reaches new logic. Here `Callbacks = 2` and `Loadings = 2` count callbacks and loading events. They do not give the total number of CNF clauses.

Diagnostic entry points often depend on internal objects. Use a small design to isolate a stage and trace the corresponding handler branch.

## Options

```text
&sattest [-cvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle dynamic CNF loading | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original input and use a separate process. Experimental paths can be incomplete or write diagnostic files.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L90) · [`Abc_CommandAbc9SatTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1853)

Symbols in the handler · [`Bmc_LoadTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1855)

[`help`](help.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
