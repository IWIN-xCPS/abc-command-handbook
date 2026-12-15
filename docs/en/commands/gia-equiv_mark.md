# `&equiv_mark`

[简体中文](../../zh/commands/gia-equiv_mark.md)

Mark equivalences from an external miter produced by `&srm -s` and at least partially solved.

![Miter from &srm -s → Read available verdicts → Mark equivalence relations](../figures/gia-equiv_mark.svg)

## When to use

Transfer solver information from a comparison circuit back to the original graph.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&equiv_mark checked-miter.aig
```

## How it works

By default the miter needs one output per original output plus one per candidate. Proved outputs mark the corresponding relations for merging by `&reduce`.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
&equiv_mark [-fvh] <miter.aig>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-f` | toggle the use of filtered equivalences | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L136) · [`Abc_CommandAbc9EquivMark`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3616)

Symbols in the handler · [`Gia_ManEquivMark`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3618)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [Glossary](../glossary.md)
