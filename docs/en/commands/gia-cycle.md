# `&cycle`

[简体中文](../../zh/commands/gia-cycle.md)

Simulate several cycles and use the reached state as the new initialization. Subsequent reachability conclusions depend on this starting state.

![Initial state → Simulate N cycles → Reached state becomes start](../figures/gia-cycle.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&cycle -F 2
&ps
```

Example output

```text
pipeline : i/o =      1/      1  ff =      2  and =       1  lev =    1 (   0.33)  mem = 0.00 MB
```

## How it works

Advancing the starting state with `-F 2` preserves both registers, as `ff = 2` shows. Use `&frames` to unroll time into combinational logic.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
&cycle [-F num] [-cvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of frames to simulate | 10 |
| `-c` | toggle using PI values from the current CEX | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L141) · [`Abc_CommandAbc9Cycle`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4761)

Symbols in the handler · [`Gia_ManDupCycled`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4798)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
