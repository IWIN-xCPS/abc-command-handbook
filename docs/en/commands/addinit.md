# `addinit`

[简体中文](../../zh/commands/addinit.md)

Load the matching `.init` file, handle unspecified initial values, hash the circuit and normalize initialization to zero. Prepare both `controller.blif` and `controller.init` for the example.

![Matching .init file → Handle unknown starts → Hash and normalize to zero](../figures/addinit.svg)

## When to use

Before running the example · [`read`](read.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias addinit` to inspect this sequence.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read controller.blif
addinit
```

## How it works

To normalize a register initialized to 1, store the complemented state and adjust both ends accordingly. The register starts at 0 while the surrounding logic sees the original initial value.

```text
read_init
undc
strash
zero
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L121)

[`read_init`](read_init.md) · [`undc`](undc.md) · [`strash`](strash.md) · [`zero`](zero.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [Glossary](../glossary.md)
