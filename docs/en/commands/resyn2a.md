# `resyn2a`

[简体中文](../../zh/commands/resyn2a.md)

Alternate balancing and rewriting across eight passes, allowing zero gain later. Compare with `resyn2` to assess refactoring.

![Four balances → Interleave four rewrites → Later rewrites allow ties · At steps 5 and 7, rwz permits replacements that save no nodes. The following balance pass can then exploit a new grouping.](../figures/resyn2a.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias resyn2a` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
strash
resyn2a
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  4
```

## How it works

The script interleaves four balancing passes with four rewrites. The example keeps 20 ANDs while depth falls from 7 to 4, showing how regrouping alone can shorten the longest path.

```text
b
rw
b
rw
rwz
b
rwz
b
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L112)

[`balance`](balance.md) · [`rewrite`](rewrite.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
