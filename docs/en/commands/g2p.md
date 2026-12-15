# `g2p`

[简体中文](../../zh/commands/g2p.md)

Derive a network from an existing gate abstraction, write `2.aig` and run PDR. Check abstraction data and the fixed filename first.

![Existing gate abstraction → Derive and write 2.aig → Run PDR on abstraction](../figures/g2p.svg)

## When to use

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias g2p` to inspect this sequence.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
g2p
```

## How it works

`&gla_derive` produces an abstract circuit. A counterexample there may arise from relaxed logic constraints, so replay it on the original design.

```text
&ps
&gla_derive
&put
w 2.aig
pdr -v
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L124)

[`&ps`](gia-ps.md) · [`&gla_derive`](gia-gla_derive.md) · [`&put`](gia-put.md) · [`write`](write.md) · [`pdr`](pdr.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [Glossary](../glossary.md)
