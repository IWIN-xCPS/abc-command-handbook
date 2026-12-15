# `drwsat2`

[简体中文](../../zh/commands/drwsat2.md)

Hash first, alternate DAR rewriting, refactoring and balancing, and merge signals midway with a low-conflict `ifraig` pass.

![Hash and optimize with DAR → Merge via ifraig -C 20 → Continue DAR passes](../figures/drwsat2.svg)

## When to use

Before running the example · [`read`](read.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias drwsat2` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
drwsat2
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     19  lev =  4
```

## How it works

`ifraig -C 20` limits each local proof to 20 conflicts. The example ends at 19 ANDs and 4 levels compared with 20 ANDs and 7 levels from `drwsat` alone.

```text
st
drw
b -l
drw
drf
ifraig -C 20
drw
b -l
drw
drf
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L119)

[`strash`](strash.md) · [`drw`](drw.md) · [`balance`](balance.md) · [`drf`](drf.md) · [`ifraig`](ifraig.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [Glossary](../glossary.md)
