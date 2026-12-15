# `&status`

[简体中文](../../zh/commands/gia-status.md)

Report the status of the current GIA miter. Inspect unresolved outputs before selecting a proof engine.

![Current miter → Inspect output statuses → Locate unresolved targets](../figures/gia-status.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&status
```

Example output

```text
Outputs =       1.  Unsat =       0.  Sat =       0.  Undec =       1.
```

## How it works

Here `Undec = 1` leaves one output open. Continue with a suitable solver.

A typical combinational miter compares paired outputs and ORs their differences. Any assignment activating that signal distinguishes the two designs.

## Options

```text
&status [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check name and position matching. Implication rules out differences in only one direction. Equivalence requires both.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L129) · [`Abc_CommandAbc9Status`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2691)

Symbols in the handler · [`Gia_ManPrintMiterStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2710)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
