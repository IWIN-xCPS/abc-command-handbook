# `onehot`

[简体中文](../../zh/commands/onehot.md)

Convert binary states of a sequential logic network to one-hot encoding, trading more registers for different decoding logic.

![Two binary bits → Allocate one bit per state → Four one-hot registers · Read the four-bit code from right to left starting at state 0. Binary 01 activates only state bit 1.](../figures/onehot.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/flows/safe.blif
onehot
print_stats
```

Example output

```text
interlock                     : i/o =    1/    1  lat =    4  nd =     9  edge =     18  cube =     9  lev = 3
```

## How it works

Two binary bits encode four states. This run uses four registers after conversion, allocating positions even for unreachable states.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
onehot [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L110) · [`Abc_CommandOneHot`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L903)

Symbols in the handler · [`Abc_NtkConvertOnehot`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L907)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [Glossary](../glossary.md)
