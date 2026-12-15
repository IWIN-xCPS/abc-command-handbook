# `src_rs`

[简体中文](../../zh/commands/src_rs.md)

Hash first and try resubstitution with 6, 9 and 12 cut leaves, allowing two new nodes per replacement and relaxing level bounds.

![Search cuts up to 6 leaves → Raise the limit to 9 → Then allow 12 leaves · Each pass allows up to two new nodes. The dots show the upper bound on cut inputs.](../figures/src_rs.svg)

## When to use

Before running the example · [`read`](read.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias src_rs` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
src_rs
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

`-N 2` allows up to two new nodes per replacement and a positive gain requires removing more old nodes than were added. The example ends at 20 ANDs and 7 levels.

```text
st
rs -K 6 -N 2 -l
rs -K 9 -N 2 -l
rs -K 12 -N 2 -l
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L132)

[`strash`](strash.md) · [`resub`](resub.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [Glossary](../glossary.md)
