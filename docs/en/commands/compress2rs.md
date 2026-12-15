# `compress2rs`

[简体中文](../../zh/commands/compress2rs.md)

Interleave compression with resubstitution searches from six to twelve cut leaves, allowing extra depth for sharing.

![Relax level bounds → Resubstitute at K = 6…12 → Allow two new nodes with -N 2](../figures/compress2rs.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `c2rs`

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias compress2rs` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
strash
compress2rs
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     19  lev =  5
```

## How it works

Each cut size gets a resubstitution pass with `-N 2`, allowing up to two new nodes to replace larger logic. The example reaches 19 ANDs at 5 levels.

```text
b -l
rs -K 6 -l
rw -l
rs -K 6 -N 2 -l
rf -l
rs -K 8 -l
b -l
rs -K 8 -N 2 -l
rw -l
rs -K 10 -l
rwz -l
rs -K 10 -N 2 -l
b -l
rs -K 12 -l
rfz -l
rs -K 12 -N 2 -l
rwz -l
b -l
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L136)

[`balance`](balance.md) · [`resub`](resub.md) · [`rewrite`](rewrite.md) · [`refactor`](refactor.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
