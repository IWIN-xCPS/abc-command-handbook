# `src_rws`

[简体中文](../../zh/commands/src_rws.md)

Alternate rewriting and resubstitution while increasing the cut bound from 6 to 12. Compare with `src_rw` to assess the added resubstitution passes.

![Rewrite, resubstitute at 6 → Zero-gain rewrite, then 9 → Repeat with limit 12 · rwz allows changes with no immediate saving. Each resubstitution sees the graph left by the preceding rewrite.](../figures/src_rws.svg)

## When to use

Before running the example · [`read`](read.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias src_rws` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
src_rws
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  5
```

## How it works

The alternating flow produces 20 ANDs and 5 levels, matching `src_rw` here. Equal totals can hide different local connections, so compare LUT counts after mapping too.

```text
st
rw -l
rs -K 6 -N 2 -l
rwz -l
rs -K 9 -N 2 -l
rwz -l
rs -K 12 -N 2 -l
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L133)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`resub`](resub.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [Glossary](../glossary.md)
