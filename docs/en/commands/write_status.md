# `write_status`

[简体中文](../../zh/commands/write_status.md)

Save the latest solver status as a log. Export the design and witness separately when both are needed.

![Ask for a satisfying input → The solver finds 11 → Record the SAT result · Write the result before another query replaces it. The log stores solver information separately from the circuit file.](../figures/write_status.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md) → [`strash`](strash.md) → [`sat`](sat.md)

## Quick start

```abc
read_truth 8
strash
sat
write_status state.log
```

Output files · `state.log`

Example output

```text
SATISFIABLE    Time =     0.00 sec
```

## How it works

This records the SAT result in `state.log`. Write it before a later query replaces the status.

A verification status belongs to a particular design, output and solver run. Scripts can use it to choose the next action.

## Options

```text
write_status [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the help massage | — |

## Pitfalls

Avoid stale results after loading or solving another design. Handle open, proved and refuted outcomes separately.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L177) · [`IoCommandWriteStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4348)

Symbols in the handler · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4352)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`write_cex`](write_cex.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`sat`](sat.md) · [Glossary](../glossary.md)
