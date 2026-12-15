# `&resyn2rs`

[简体中文](../../zh/commands/gia-resyn2rs.md)

Move the GIA through the ordinary workspace for `resyn2rs` and its eight interleaved resubstitution passes, then retrieve the graph.

![&put from GIA → resyn2rs with 8 resub passes → &get optimized graph](../figures/gia-resyn2rs.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias &resyn2rs` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
strash
&get
&resyn2rs
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      19  lev =    4 (   3.67)  mem = 0.00 MB
```

## How it works

The final `&ps` reports 19 ANDs at 4 levels. Save any separate comparison network in the ordinary workspace to a file first because the opening `&put` replaces it.

```text
&put
resyn2rs
&get
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L138)

[`&put`](gia-put.md) · [`resyn2rs`](resyn2rs.md) · [`&get`](gia-get.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
