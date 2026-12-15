# `share`

[简体中文](../../zh/commands/share.md)

Regroup the AIG into multi-input nodes, convert to SOP, extract common factors and finish with `resyn2`.

![Group AIG into logic nodes → Extract terms with SOP and fx → Finish with resyn2](../figures/share.svg)

## When to use

Before running the example · [`read`](read.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias share` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
share
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     19  lev =  4
```

## How it works

`fx` extracts shared expressions from sums of products before `resyn2` rebuilds the AIG. The final `and = 19` reflects the entire flow, so compare statistics immediately around `fx` to isolate extraction.

```text
st
multi -m
sop
fx
resyn2
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L120)

[`strash`](strash.md) · [`multi`](multi.md) · [`sop`](sop.md) · [`fx`](fx.md) · [`resyn2`](resyn2.md) · [`alias`](alias.md) · [`source`](source.md) · [`read`](read.md) · [Glossary](../glossary.md)
