# `&scl`

[简体中文](../../zh/commands/gia-scl.md)

Perform structural sequential cleanup. Inspect register counts and output cones to see which logic remains.

![Sequential graph → Prune unused structures → Recount registers · Both registers contribute to bad in this sample. Neither disappears during the backward traversal.](../figures/gia-scl.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&scl
&ps
```

Example output

```text
pipeline : i/o =      1/      1  ff =      2  and =       1  lev =    1 (   0.33)  mem = 0.00 MB
```

## How it works

Tracing backwards from observable logic identifies needed registers. Both state bits survive here because they determine the bad output.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
&scl [-cevwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle removing stuck-at constant registers | yes |
| `-e` | toggle removing equivalent-driver registers | yes |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing verbose info about equivalent flops | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L134) · [`Abc_CommandAbc9Scl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3933)

Symbols in the handler · [`Gia_ManBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3967) · [`Gia_ManRegBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3967) · [`Gia_ManSweepWithBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3974) · [`Gia_ManSeqStructSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3983)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
