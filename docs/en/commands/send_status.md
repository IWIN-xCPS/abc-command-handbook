# `send_status`

[简体中文](../../zh/commands/send_status.md)

Report the current verification status and available trace to the host in bridge mode.

![Solver result and trace → Bridge session channel → Status in host process](../figures/send_status.svg)

## When to use

For terminal inspection use `print_status`.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
send_status
```

## How it works

For a SAT result the bridge requires a concrete counterexample in the session. Clearing that witness makes the command stop before transmission.

A verification status belongs to a particular design, output and solver run. Scripts can use it to choose the next action.

## Options

```text
send_status
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Avoid stale results after loading or solving another design. Handle open, proved and refuted outcomes separately.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L77) · [`Abc_CommandSendStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L200)

Symbols in the handler · [`Gia_ManToBridgeResult`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L202)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`write_cex`](write_cex.md) · [Glossary](../glossary.md)
