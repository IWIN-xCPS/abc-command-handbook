# `superc`

[简体中文](../../zh/commands/superc.md)

Expose equivalent supergate implementations on a hashed AIG to broaden the structural alternatives for later mapping.

![Hashed AIG → Find equivalent supergates → Choices for mapping](../figures/superc.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read_super`](read_super.md) → [`read`](read.md) → [`strash`](strash.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_genlib cells.genlib
read_super cells.super
read examples/pilot.blif
strash
superc
```

## How it works

With GENLIB present and no supergate library loaded, the pass derives one from the current gates. Load a specific precomputed set with `read_super` before running it.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
superc [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L85) · [`Abc_CommandSuperChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1472)

Symbols in the handler · [`Abc_NtkSuperChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1476)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read_genlib`](read_genlib.md) · [`read_super`](read_super.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
