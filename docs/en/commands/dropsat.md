# `dropsat`

[简体中文](../../zh/commands/dropsat.md)

Use per-output counterexamples to force already refuted outputs low and clean up their logic, leaving other targets for further solving.

![Per-output witnesses → Tie refuted targets low → Clean up remaining logic](../figures/dropsat.svg)

## When to use

Before running the example · [`bmc3`](bmc3.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
bmc3 -az -F 5
dropsat
```

## How it works

Every output needs a corresponding array slot. A mismatch between trace-array length and current output count prevents processing.

A counterexample records an initial state and an input sequence. Replay should activate the reported output at the indicated frame.

## Options

```text
dropsat [-sh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-s` | toggles skipping sequential sweep | no |
| `-v` | toggles verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Restore the input and register correspondence after reordering. Trace format, bit order and frame numbering matter.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L119) · [`Abc_CommandDropSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L824)

Symbols in the handler · [`Abc_NtkDropSatOutputs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L826) · [`Abc_NtkDarLatchSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L869)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`bmc3`](bmc3.md) · [Glossary](../glossary.md)
