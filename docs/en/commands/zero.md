# `zero`

[简体中文](../../zh/commands/zero.md)

Adjust register polarity for zero initialization before using solvers that require an all-zero starting state.

![Original q starts at 1 → Store z = ¬q instead → Invert both sides of z · At reset z is 0, so reading ¬z gives the original 1. Loading ¬D at each edge preserves the same visible state sequence.](../figures/zero.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`init`](init.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
init -S 01
zero
print_stats
```

Example output

```text
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## How it works

For an initially high state bit `q`, ABC can store `¬q` and adjust the logic reading and writing it. Simply setting the original bit to zero could change first-frame behavior.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
zero [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L108) · [`Abc_CommandZero`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L748)

Symbols in the handler · [`Abc_NtkRestrashZero`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L785)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`init`](init.md) · [Glossary](../glossary.md)
