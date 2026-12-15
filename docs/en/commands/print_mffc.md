# `print_mffc`

[简体中文](../../zh/commands/print_mffc.md)

Inspect maximum fanout-free cones to estimate how much logic removing a root could release.

![Start at n14 → Stop at primary inputs → One node in the cone · The first AND of pilot has only primary inputs upstream. Its cone contains the gate itself. A larger cone must stop at any node still needed elsewhere.](../figures/print_mffc.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
print_mffc
```

Example output

```text
Node =    n14 : Supp =   2  Cone =   1  ( n14 )
Node =    n20 : Supp =   7  Cone =   6  ( n15 n16 n17 n18 n19 n20 )
Node =    n27 : Supp =   6  Cone =   7  ( n21 n22 n25 n23 n24 n26 n27 )
Node =    n30 : Supp =   2  Cone =   3  ( n28 n29 n30 )
Node =    n33 : Supp =   3  Cone =   6  ( n28 n29 n30 n31 n32 n33 )
```

## How it works

Trace back from the root and stop at nodes still needed outside the cone. Read `Supp` for the boundary and `Cone` for its size.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
print_mffc [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L99) · [`Abc_CommandPrintMffc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L566)

Symbols in the handler · [`Abc_NtkPrintMffc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L570)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
