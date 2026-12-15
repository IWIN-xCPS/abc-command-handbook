# `dsd_match`

[简体中文](../../zh/commands/dsd_match.md)

Check whether stored DSD structures fit a target cell. Set a conflict budget for each matching attempt.

![Stored DSD structure → Check fit to a target cell → Try SAT if needed](../figures/dsd_match.svg)

## When to use

Before running the example · [`dsd_load`](dsd_load.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
dsd_load cells.dsd
dsd_match -K 4
```

## How it works

With `-K 4` the command skips functions supported on at most four variables because one LUT suffices. Larger functions undergo a structural test and, when needed, a SAT decomposition check.

Disjoint-support decomposition seeks subfunctions over non-overlapping input sets. A component that cannot be decomposed further may remain intact.

## Options

```text
dsd_match [-KCPI num] [-fasvh] [-S str]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | LUT size used for tuning | 0 |
| `-C num` | the maximum number of conflicts | 10000 |
| `-P num` | the maximum number of processes | 1 |
| `-I num` | skip checking if support is less than this | 0 |
| `-S str` | string representing programmable cell | not used |
| `-f` | toggles using fast check | no |
| `-a` | toggles adding tuning to the current one | no |
| `-s` | toggles using specialized check | no |
| `-v` | toggles verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check support and variable order. Different structures can implement the same function.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L154) · [`Abc_CommandDsdMatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3787)

Symbols in the handler · [`If_DsdManGetCellStr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3869) · [`Id_DsdManTuneStr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3875) · [`If_DsdManTune`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3878)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`dsd_load`](dsd_load.md) · [Glossary](../glossary.md)
