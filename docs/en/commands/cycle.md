# `cycle`

[简体中文](../../zh/commands/cycle.md)

Simulate several cycles and use the resulting state as the new initialization. AIG inputs default to random binary values. Use `-x` for unknowns.

![Current state → Simulate several cycles → Use final state as reset](../figures/cycle.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
cycle -F 2
print_stats
```

Example output

```text
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## How it works

After two shifts, the two input samples determine the new starting state. Both registers remain, so `lat` alone cannot show the new values.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
cycle [-F num] [-xvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of frames to simulate | 100 |
| `-x` | use x-valued primary inputs | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L122) · [`Abc_CommandCycle`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2748)

Symbols in the handler · [`Abc_NtkCycleInitState`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2755) · [`Abc_NtkCycleInitStateSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2756)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
