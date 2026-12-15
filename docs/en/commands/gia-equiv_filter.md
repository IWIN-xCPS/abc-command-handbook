# `&equiv_filter`

[简体中文](../../zh/commands/gia-equiv_filter.md)

Discard disproved speculative reductions.

![Speculative reductions → Apply counterexamples → Remove disproved relations](../figures/gia-equiv_filter.svg)

## When to use

The session must already hold the indices of refuted SRM outputs.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&equiv_filter
```

## How it works

The command rebuilds the speculative reduction miter to map failed output indices back to candidates. Reordering the graph after collecting the indices can invalidate the correspondence.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
&equiv_filter [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L137) · [`Abc_CommandAbc9EquivFilter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3681)

Symbols in the handler · [`Gia_ManEquivFilter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3683)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [Glossary](../glossary.md)
