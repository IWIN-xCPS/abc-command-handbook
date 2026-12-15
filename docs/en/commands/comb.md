# `comb`

[简体中文](../../zh/commands/comb.md)

Cut at registers to expose present state as inputs and next state as outputs. Use `-L` to add latches to a combinational network.

![Two registers in bug.blif → Expose both ends of each → One combinational step · Inputs become en, q, r. Outputs become bad and the two next-state values. A caller must connect successive steps.](../figures/comb.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
comb
print_stats
```

Example output

```text
pipeline                      : i/o =    3/    3  lat =    0  and =      1  lev =  1
```

## How it works

Each of the two registers contributes one input and one output. The interface grows from `1/1` to `3/3` and `lat` drops to 0.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
comb [-L <num>] [-lh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-L <num>` | number of latches to add to comb network (0 = do not add) | 0 |
| `-l` | toggle converting latches to PIs/POs or removing them | convert |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L113) · [`Abc_CommandComb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L331)

Symbols in the handler · [`Abc_NtkMakeSeq`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L337) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L386) · [`Abc_NtkMakeComb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L390)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
