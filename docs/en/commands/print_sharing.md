# `print_sharing`

[简体中文](../../zh/commands/print_sharing.md)

Count shared nodes in transitive fanin cones of combinational outputs. Optimizing cones independently may duplicate that logic.

![Number the three outputs → Find the shared node ab → Shared nodes per pair · Both match and mux reuse a ∧ b. The parity output shares inputs with them but no internal AND node.](../figures/print_sharing.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
print_sharing
```

Example output

```text
Statistics about sharing of logic nodes among the CO pairs.
(CO1,CO2)=NumShared : (0,1)=1 (0,2)=0 (1,2)=0
```

## How it works

Intersect the cones reachable from two outputs. More overlap tends to leave fewer exclusive nodes to remove on one side.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
print_sharing [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | Source · Toggle `fUseLibrary`. No subsequent use was found | — |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L115) · [`Abc_CommandPrintSharing`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1385)

Symbols in the handler · [`Abc_NtkPrintSharing`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1391)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
