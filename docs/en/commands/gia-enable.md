# `&enable`

[简体中文](../../zh/commands/gia-enable.md)

Model enables by adding a register feedback selection path that holds state. Removal mode targets existing enable structures.

![New data D and state Q → Enable selects D or Q → Load data or hold state · The mux feeds the register. EN = 0 recirculates Q, while EN = 1 loads D at the next clock edge.](../figures/gia-enable.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&enable
&ps
```

Example output

```text
pipeline : i/o =      2/      1  ff =      2  and =       7  lev =    2 (   1.67)  mem = 0.00 MB
```

## How it works

The example adds one enable input shared by both registers. Each input mux selects new data or the stored value, keeping `ff` at 2 while `and` grows from 1 to 7.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
&enable [-rvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-r` | toggle adding vs. removing enables | add |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L132) · [`Abc_CommandAbc9Enable`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3758)

Symbols in the handler · [`Gia_ManRemoveEnables`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3787) · [`Gia_ManDupSelf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3789)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
