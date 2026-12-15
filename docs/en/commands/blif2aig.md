# `blif2aig`

[简体中文](../../zh/commands/blif2aig.md)

Resolve unknown initialization, hash the loaded network and normalize to a zero initial state. Load the BLIF file before invoking this alias.

![Already loaded BLIF → Resolve unknowns and hash → AIG with zero initial state](../figures/blif2aig.svg)

## When to use

Before running the example · [`read`](read.md)

Aliases and shortcuts · `fix_blif`

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias blif2aig` to inspect this sequence.

## Quick start

```abc
read examples/flows/bug.blif
blif2aig
print_stats
```

Example output

```text
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## How it works

The result still shows `lat = 2`, so both state bits remain. For combinational analysis across frames, transfer to GIA and unroll with `&frames`.

```text
undc
strash
zero
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L122)

[`undc`](undc.md) · [`strash`](strash.md) · [`zero`](zero.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [Glossary](../glossary.md)
