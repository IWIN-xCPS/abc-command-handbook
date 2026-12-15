# `cubeenum`

[简体中文](../../zh/commands/cubeenum.md)

Enumerate configurations reachable from the starting arrangement of a 2×2×2 puzzle cube to study state-space traversal.

![Initial 2×2×2 cube → Explore legal moves → Count reachable positions](../figures/cubeenum.svg)

## When to use

Explore how many more positions become reachable with one extra move.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
cubeenum
```

## How it works

The `-z` switch selects zero-suppressed decision diagrams (ZDDs) for enumeration. Both paths start from a built-in problem and require no loaded circuit.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
cubeenum [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-z` | toggle using ZDD-based algorithm | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L81) · [`Abc_CommandCubeEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1398)

Symbols in the handler · [`Abc_EnumerateCubeStates`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1400) · [`Abc_EnumerateCubeStatesZdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1401)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
