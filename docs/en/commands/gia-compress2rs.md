# `&compress2rs`

[简体中文](../../zh/commands/gia-compress2rs.md)

Transfer the GIA to the ordinary workspace, interleave resubstitution with relaxed-level compression and retrieve the result.

![&put to regular network → compress2rs with -l passes → &get back to GIA](../figures/gia-compress2rs.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias &compress2rs` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
strash
&get
&compress2rs
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      19  lev =    5 (   4.00)  mem = 0.00 MB
```

## How it works

The example moves from 20 ANDs at 7 levels to 19 at 5. Expand `compress2rs` in the ordinary workspace to add per-pass checkpoints.

```text
&put
compress2rs
&get
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L139)

[`&put`](gia-put.md) · [`compress2rs`](compress2rs.md) · [`&get`](gia-get.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
