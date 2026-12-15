# `compress`

[简体中文](../../zh/commands/compress.md)

Alternate balancing and rewriting in the six steps of `resyn`, relaxing level requirements with `-l` on every pass.

![Balance and rewrite → Rewrite at zero gain, balance → Repeat the last two steps · All six passes use -l. The two rwz passes can change sharing even when the AND count stays fixed.](../figures/compress.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias compress` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
strash
compress
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  4
```

## How it works

Both `rwz` passes permit rewrites with zero immediate node savings, exposing new groupings for later balancing. The example retains 20 ANDs and drops from 7 levels to 4.

```text
b -l
rw -l
rwz -l
b -l
rwz -l
b -l
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L114)

[`balance`](balance.md) · [`rewrite`](rewrite.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
