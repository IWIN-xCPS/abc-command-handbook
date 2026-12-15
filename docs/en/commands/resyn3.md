# `resyn3`

[简体中文](../../zh/commands/resyn3.md)

Interleave balancing and resubstitution at several cut sizes. Later `rsz` passes relax the gain threshold.

![Balance and resubstitute → Allow zero gain with rsz → Balance after rsz -K 5](../figures/resyn3.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias resyn3` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
strash
resyn3
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  4
```

## How it works

The final `rsz -K 5` uses cuts of at most five leaves and is followed by another balancing pass. The example ends at 20 ANDs and 4 levels, with both operations contributing to the search.

```text
b
rs
rs -K 6
b
rsz
rsz -K 6
b
rsz -K 5
b
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L113)

[`balance`](balance.md) · [`resub`](resub.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
