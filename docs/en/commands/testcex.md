# `testcex`

[简体中文](../../zh/commands/testcex.md)

Replay a trace against a graph to check which output it triggers. The default checks the GIA and `-a` selects the regular AIG.

![Replay the stored inputs → Reconstruct the state trace → Check the reported failure · On bug.blif, replay reaches bad = 1 at frame 2. A successful replay verifies this witness without ruling out shorter ones.](../figures/testcex.svg)

## When to use

The example starts with a bounded search for a counterexample.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`bmc`](bmc.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
bmc -F 3
testcex -a
```

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
Main AIG: The cex is correct.
```

## How it works

The example reports output 0 firing in frame 2. `The cex is correct` confirms that replaying this input sequence reproduces the event, while a shorter trace may also exist.

A counterexample records an initial state and an input sequence. Replay should activate the reported output at the indicated frame.

## Options

```text
testcex [-O num] [-ah]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-O num` | the number of real POs in the PO list | 0 |
| `-a` | toggle checking the current AIG or the &-AIG | &-AIG |
| `-h` | print the command usage | — |

## Pitfalls

Restore the input and register correspondence after reordering. Trace format, bit order and frame numbering matter.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L97) · [`Abc_CommandTestCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L742)

Symbols in the handler · [`Abc_NtkVerifyCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L793) · [`Gia_ManFindFailedPoCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L814)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`bmc`](bmc.md) · [Glossary](../glossary.md)
