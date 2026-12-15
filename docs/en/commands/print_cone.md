# `print_cone`

[简体中文](../../zh/commands/print_cone.md)

Inspect output cones across time frames on a sequential design to trace state dependencies.

![Output at frame k → Trace across registers → Earlier state dependencies](../figures/print_cone.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `pcon`

## Quick start

```abc
read examples/flows/bug.blif
strash
print_cone
```

Example output

```text
The format of this print-out: For each PO, x:a b=c+d+e, where
- x is the time-frame counting back from the PO
- a is the total number of registers in the COI of the PO so far
…
- e is the number of registers in b in common with other time-frames
    PO   0  0:2 2=2+0+0  1:2 1=0+1+0
```

## How it works

Look for newly reached state bits at each frame of an output. Trace their next-state logic further back.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
print_cone [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | Source · Toggle `fUseLibrary`. No subsequent use was found | — |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L118) · [`Abc_CommandPrintCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1611)

Symbols in the handler · [`Abc_NtkDarPrintCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1643)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
