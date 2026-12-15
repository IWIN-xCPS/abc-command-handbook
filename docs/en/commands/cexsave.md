# `cexsave`

[简体中文](../../zh/commands/cexsave.md)

Copy the current sequential counterexample to a separate slot for later loading or merging.

![Current failure at t = 2 → Copy the witness → Replace the saved trace · The two high en inputs are part of the witness. Another cexsave overwrites this single saved copy.](../figures/cexsave.svg)

## When to use

The example starts with a bounded search for a counterexample.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`bmc`](bmc.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
bmc -F 3
cexsave
```

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
```

## How it works

BMC first finds a failure at frame 2. Saving again frees the previous copy, so this slot retains only one trace.

A counterexample records an initial state and an input sequence. Replay should activate the reported output at the indicated frame.

## Options

```text
cexsave [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Restore the input and register correspondence after reordering. Trace format, bit order and frame numbering matter.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L98) · [`Abc_CommandCexSave`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L845)

Symbols in the handler · [`Abc_CexDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L865)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`bmc`](bmc.md) · [Glossary](../glossary.md)
