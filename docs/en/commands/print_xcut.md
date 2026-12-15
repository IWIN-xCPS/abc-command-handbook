# `print_xcut`

[简体中文](../../zh/commands/print_xcut.md)

Measure the crosscut between visited and pending logic to estimate how many signals a traversal must keep live.

![Process logic in order → Keep signals with future uses → Peak live count in pilot · A signal stays live until its last consumer is visited. The peak depends on traversal order, even for the same circuit.](../figures/print_xcut.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
print_xcut
```

Example output

```text
Max cross cut size =      3.  Ratio =   8.82 %
```

## How it works

An evaluated node stays live while an unprocessed consumer needs it. The traversal in this example peaks at three.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
print_xcut [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | Source · Toggle `fUseLibrary`. No subsequent use was found | — |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L116) · [`Abc_CommandPrintXCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1437)

Symbols in the handler · [`Abc_NtkCrossCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1443)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
