# `|merge`

[简体中文](../../zh/commands/pla-merge.md)

Intended to merge PLA product terms that differ in one position. The merge step is inactive, so the cover stays unchanged.

## When to use

Before running the example · [`|read`](pla-read.md)

## Quick start

Use this example to see what the command returns.

```abc
|read examples/lab/logic.pla
|merge
|ps
```

Example output

```text
logic            :  In =   2  Out =   2  Cube =       3  LitIn =       6  LitOut =       4  Div =     0
```

## How it works

For equal outputs, `10` and `11` could merge to `1-`. Here `Pla_ManDist1Merge` simply returns zero. The example’s `Cube = 3` describes the original cover. To minimize a PLA file, try `espresso`.

## Options

```text
|merge [-mvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-m` | **No effect.** Does not change merging. | — |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Distinguish free input literals from output don’t-cares. Check the declared cover type and output phase.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L63) · [`Abc_CommandMerge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L404) · [Backend and limitations](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaMerge.c#L44)

Symbols in the handler · [`Pla_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L406) · [`Pla_ManDist1Merge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L431)

[`espresso`](espresso.md) · [`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [`|read`](pla-read.md) · [Glossary](../glossary.md)
