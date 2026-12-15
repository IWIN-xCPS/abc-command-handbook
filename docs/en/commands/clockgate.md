# `clockgate`

[简体中文](../../zh/commands/clockgate.md)

Derive clock gating where register updates are unobservable at outputs. An optional care network restricts the analysis.

![Compare D with Q → If equal, hold Q → Allow updates when needed · A clock edge with D = Q would rewrite the same bit. Gating can suppress that edge. When D differs, a later enabled edge captures the new value.](../figures/clockgate.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `cg`

## Quick start

```abc
read examples/flows/safe.blif
strash
clockgate
print_stats
```

Example output

```text
interlock                     : i/o =    1/    1  lat =    2  and =      3  lev =  1
```

## How it works

A register can hold its state when its next value equals its current value. Two registers remain in the example, so their count alone cannot measure gating benefits.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
clockgate [-LNDCVK <num>] [-avwh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-L num` | max level number of a clock gate | 25 |
| `-N num` | max number of candidates for a flop | 1000 |
| `-D num` | max number of ODC levels to consider | 0 |
| `-C num` | max number of conflicts at a node | 10 |
| `-V num` | min number of vars to recycle SAT solver | 1000 |
| `-K num` | min number of flops to recycle SAT solver | 10 |
| `-a` | toggle minimizing area-only | no |
| `-v` | toggle verbose output | no |
| `-w` | toggle even more detailed output | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L125) · [`Abc_CommandClockGate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3101)

Symbols in the handler · [`Abc_NtkDarClockGate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3107) · [`Cgt_SetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3111) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3206)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
