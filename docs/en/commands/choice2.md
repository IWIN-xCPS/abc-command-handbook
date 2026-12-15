# `choice2`

[简体中文](../../zh/commands/choice2.md)

Capture the input, balanced graph and successive resynthesis results to offer the mapper more equivalent structures.

![Capture initial and balanced → Add resynthesis snapshots → Merge five snapshots · Adding a snapshot after balancing and another resyn2 result gives five total. A mapper can choose among equivalent local structures.](../figures/choice2.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias choice2` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
strash
choice2
print_stats
```

Example output

```text
Fraiging part    1  (out of    1)  PI =    10. PO =     3. And =     36. Lev =    4.                                                                                          pilot      …
```

## How it works

The script stores five snapshots. Both this run and the three-snapshot `choice` end at 32 ANDs and 5 choices, so extra snapshots need not contribute distinct structures.

```text
fraig_store
balance
fraig_store
resyn
fraig_store
resyn2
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

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L117)

[`fraig_store`](fraig_store.md) · [`balance`](balance.md) · [`resyn`](resyn.md) · [`resyn2`](resyn2.md) · [`fraig_restore`](fraig_restore.md) · [`alias`](alias.md) · [`source`](source.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
