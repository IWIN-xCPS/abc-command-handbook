# `cexmerge`

[简体中文](../../zh/commands/cexmerge.md)

Use a shorter current trace to replace part of a saved counterexample. The merged trace goes back into storage.

![Old segment from s to u → Select frames F to G → Replace by a shorter path · Validate the replacement on the original design. A shorter failing trace must still reproduce the error.](../figures/cexmerge.svg)

## When to use

Use it when a shorter trace can replace part of a saved counterexample.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
cexmerge -F 1 -G 4
```

## How it works

Frame indices start at zero. Confirm that the new trace can shorten the selected interval or the handler will reject the replacement.

A counterexample records an initial state and an input sequence. Replay should activate the reported output at the indicated frame.

## Options

```text
cexmerge [-FG num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | 0-based number of the starting frame | 0 |
| `-G num` | 0-based number of the ending frame | 1000000000 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Restore the input and register correspondence after reordering. Trace format, bit order and frame numbering matter.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L101) · [`Abc_CommandCexMerge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1052)

Symbols in the handler · [`Abc_CexMerge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1112)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [Glossary](../glossary.md)
