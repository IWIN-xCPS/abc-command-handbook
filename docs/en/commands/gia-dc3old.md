# `&dc3old`

[简体中文](../../zh/commands/gia-dc3old.md)

Interleave balancing with six-input and four-input `&jf` passes. Expand the alias to observe each stage.

![Balance the GIA → Interleave &jf at K = 6, 4 → Check ANDs and depth](../figures/gia-dc3old.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias &dc3old` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
strash
&get
&dc3old
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.00)  mem = 0.00 MB
```

## How it works

The example keeps 20 ANDs while `lev` drops from 7 to 5. Regrouping a long chain can shorten serial dependencies with the same gate count.

```text
&b
&jf -K 6
&b
&jf -K 4
&b
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L127)

[`&b`](gia-b.md) · [`&jf`](gia-jf.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
