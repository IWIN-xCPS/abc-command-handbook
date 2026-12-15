# `dsd_filter`

[简体中文](../../zh/commands/dsd_filter.md)

Filter or clear marks in a loaded DSD manager. Clear old matches before switching target cells.

![Stored DSD entries → -m clears match flags → Ready for a new target cell](../figures/dsd_filter.svg)

## When to use

Before running the example · [`dsd_load`](dsd_load.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
dsd_load cells.dsd
dsd_filter -m
```

## How it works

`-m` clears matching marks and `-o` resets occurrence counts. Preserve the counts if you still plan to filter by frequency with `-L`.

Disjoint-support decomposition seeks subfunctions over non-overlapping input sets. A component that cannot be decomposed further may remain intact.

## Options

```text
dsd_filter [-LK num] [-omiutsvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-L num` | remove structures with fewer occurrences that this | 0 |
| `-K num` | new LUT size to set for the DSD manager | -1 |
| `-o` | toggles cleaning occurrence counters | no |
| `-m` | toggles cleaning matching marks | no |
| `-i` | toggles inverting matching marks | no |
| `-u` | toggles marking unate functions | no |
| `-t` | toggles marking threshold functions | no |
| `-s` | toggles marking threshold functions heuristically | no |
| `-v` | toggles verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check support and variable order. Different structures can implement the same function.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L156) · [`Abc_CommandDsdFilter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3979)

Symbols in the handler · [`If_DsdManFilter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4039) · [`If_DsdManSetLutSize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4041) · [`If_DsdManCleanOccur`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4043) · [`If_DsdManCleanMarks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4045) · [`If_DsdManInvertMarks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4047)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`dsd_load`](dsd_load.md) · [Glossary](../glossary.md)
