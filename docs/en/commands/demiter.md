# `demiter`

[简体中文](../../zh/commands/demiter.md)

Try to separate a sequential comparison circuit into its two sides. Use `-d` when paired outputs have yet to be XORed.

![Sequential miter → Separate compared logic → Two sides if recoverable](../figures/demiter.svg)

## When to use

Before running the example · [`miter`](miter.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
miter first.aig second.aig
demiter
```

## How it works

Dual-output mode requires an even number of primary outputs. Four can form two pairs, while three are rejected before splitting.

A typical combinational miter compares paired outputs and ORs their differences. Any assignment activating that signal distinguishes the two designs.

## Options

```text
demiter [-dvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-d` | expects a dual-output miter (without XORs) | no |
| `-v` | toggles outputting verbose information | yes |
| `-h` | print the command usage | — |

## Pitfalls

Check name and position matching. Implication rules out differences in only one direction. Equivalence requires both.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L105) · [`Abc_CommandDemiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L523)

Symbols in the handler · [`Abc_NtkDarDemiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L527) · [`Abc_NtkDarDemiterDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L528)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [Glossary](../glossary.md)
