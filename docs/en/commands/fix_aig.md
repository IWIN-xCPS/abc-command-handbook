# `fix_aig`

[简体中文](../../zh/commands/fix_aig.md)

Convert an AIG back to logic, resolve unknown initialization, then rehash and normalize the initial state to zero.

![AIG back to logic → Resolve unknowns and rehash → All-zero initial state](../figures/fix_aig.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias fix_aig` to inspect this sequence.

## Quick start

```abc
read examples/flows/bug.blif
strash
fix_aig
print_stats
```

Example output

```text
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## How it works

The initial `logic` step lets an existing AIG enter the same initialization sequence as `blif2aig`. Both registers survive in the example.

```text
logic
undc
strash
zero
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L142)

[`logic`](logic.md) · [`undc`](undc.md) · [`strash`](strash.md) · [`zero`](zero.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [Glossary](../glossary.md)
