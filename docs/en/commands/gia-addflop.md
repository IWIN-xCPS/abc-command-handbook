# `&addflop`

[简体中文](../../zh/commands/gia-addflop.md)

Add one register with constant-zero next state to exercise sequential flows on a combinational graph. Existing registers suppress the addition.

![Combinational graph → Add a register with D = 0 → Sequential test case · The extra state bit is tied low. Existing paths to the outputs do not gain a clock cycle.](../figures/gia-addflop.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&addflop
&ps
```

Example output

```text
pilot    : i/o =     10/      3  ff =      1  and =      20  lev =    7 (   4.00)  mem = 0.00 MB
```

## How it works

Here `ff` becomes 1 and 20 ANDs remain. The extra state bit introduces no cycle of delay on the original outputs.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
&addflop [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L142) · [`Abc_CommandAbc9AddFlop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4824)

Symbols in the handler · [`Gia_ManDupAddFlop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4826)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
