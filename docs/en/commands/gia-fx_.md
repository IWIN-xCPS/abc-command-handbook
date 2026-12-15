# `&fx_`

[简体中文](../../zh/commands/gia-fx_.md)

Pass through the ordinary workspace for sweeping, SOP conversion and factor extraction, then retrieve the hashed result. The sweep step requires a logic network.

![&put mapped GIA → Sweep and extract SOP terms → Hash and retrieve with &get](../figures/gia-fx_.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias &fx_` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&fx_
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.33)  mem = 0.00 MB
```

## How it works

The example maps with `&if -K 4` first so `sweep` receives a logic network. For factor extraction alone on an existing mapping, use `&fx` directly.

```text
&put
sweep
sop
fx
st
&get
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L126)

[`&put`](gia-put.md) · [`sweep`](sweep.md) · [`sop`](sop.md) · [`fx`](fx.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`&if`](gia-if.md) · [Glossary](../glossary.md)
