# `&dc4`

[简体中文](../../zh/commands/gia-dc4.md)

Alternate balancing, seven-input and five-input `&jf` passes and factor extraction to expose sharing across rounds.

![Balance and run &jf → Extract common factors → Compare sharing and levels](../figures/gia-dc4.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias &dc4` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
strash
&get
&dc4
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      21  lev =    4 (   3.67)  mem = 0.00 MB
```

## How it works

Here `lev` falls from 7 to 4 while `and` rises from 20 to 21. If area matters, compare `&dc3` from the same input, which reaches 4 levels with 19 ANDs.

```text
&b
&jf -K 7
&fx
&b
&jf -K 5
&fx
&b
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L128)

[`&b`](gia-b.md) · [`&jf`](gia-jf.md) · [`&fx`](gia-fx.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
