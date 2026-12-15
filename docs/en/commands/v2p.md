# `v2p`

[简体中文](../../zh/commands/v2p.md)

Convert an existing variable-timeframe abstraction to gate-level form, write `1.aig` and run PDR. Check the abstraction state and fixed output filename first.

![Timeframe abstraction → Convert to gates, save 1.aig → PDR on the derived network](../figures/v2p.svg)

## When to use

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias v2p` to inspect this sequence.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
v2p
```

## How it works

`&vta_gla` combines frame-specific abstraction information at gate level and `&gla_derive` constructs the circuit. With an existing gate-level abstraction, start from `g2p`.

```text
&vta_gla
&ps
&gla_derive
&put
w 1.aig
pdr -v
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L123)

[`&vta_gla`](gia-vta_gla.md) · [`&ps`](gia-ps.md) · [`&gla_derive`](gia-gla_derive.md) · [`&put`](gia-put.md) · [`write`](write.md) · [`pdr`](pdr.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [Glossary](../glossary.md)
