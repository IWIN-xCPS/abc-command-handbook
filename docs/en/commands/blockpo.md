# `blockpo`

[简体中文](../../zh/commands/blockpo.md)

Gate outputs with a startup delay chain to hold them low for the first frames. The help’s “true” conflicts with the implemented gating.

![Shift in a 1 each cycle → Enable bits 00 → 10 → 11 → Pass outputs from frame 2 · With -F 2, the extra register pair masks frames 0 and 1. The final bit enables the original outputs.](../figures/blockpo.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
blockpo -F 2
print_stats
```

Example output

```text
pipeline                      : i/o =    1/    1  lat =    4  and =      3  lev =  2
```

## How it works

The `-F 2` delay adds two initially low control bits. The output opens after two shifts of constant 1, taking the register count from two to four.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
blockpo [-F num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of time frames | 0 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L95) · [`Abc_CommandBlockPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1111)

Symbols in the handler · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1164) · [`Saig_ManBlockPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1165) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1166) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1167)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
