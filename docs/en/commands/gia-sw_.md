# `&sw_`

[简体中文](../../zh/commands/gia-sw_.md)

Transfer with `&put`, sweep, hash and retrieve the graph. Classical `sweep` will reject the ordinary workspace if it still holds an AIG.

![&put as logic → sweep removes redundancies → strash then &get](../figures/gia-sw_.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias &sw_` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&sw_
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      23  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

The example first runs `&if -K 4` so `&put` transfers the mapping as a logic network. The final `st` rebuilds the AIG and `&get` returns it to the GIA workspace.

```text
&put
sweep
st
&get
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L125)

[`&put`](gia-put.md) · [`sweep`](sweep.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`&if`](gia-if.md) · [Glossary](../glossary.md)
