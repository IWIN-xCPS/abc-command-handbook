# `choice`

[简体中文](../../zh/commands/choice.md)

Save the initial graph, the result of `resyn` and the subsequent `resyn2` result, then combine equivalent structures as mapping choices.

![Store initial AIG → Store resyn then resyn2 → Merge three snapshots · Three snapshots can yield more than three alternatives. On pilot, five individual nodes have choices after merging.](../figures/choice.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias choice` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
strash
choice
print_stats
```

Example output

```text
Fraiging part    1  (out of    1)  PI =    10. PO =     3. And =     36. Lev =    4.                                                                                          pilot      …
```

## How it works

The script stores three snapshots yet reports `choice = 5` after merging. This field counts choices retained inside the graph, independently of the number of whole-graph snapshots.

```text
fraig_store
resyn
fraig_store
resyn2
fraig_store
fraig_restore
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L116)

[`fraig_store`](fraig_store.md) · [`resyn`](resyn.md) · [`resyn2`](resyn2.md) · [`fraig_restore`](fraig_restore.md) · [`alias`](alias.md) · [`source`](source.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
