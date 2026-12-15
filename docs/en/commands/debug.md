# `debug`

[简体中文](../../zh/commands/debug.md)

Run automated debugging with the built-in retiming check to isolate a smaller logic network that reproduces a retiming issue.

![Logic network → Shrink and retry retiming → Smaller failure case](../figures/debug.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/flows/safe.blif
debug
```

## How it works

The entry expects a logic network and supplies `Abc_NtkRetimeDebug` as the failure test. It has no CLI argument for an arbitrary check script.

Diagnostic entry points often depend on internal objects. Use a small design to isolate a stage and trace the corresponding handler branch.

## Options

```text
debug [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original input and use a separate process. Experimental paths can be incomplete or write diagnostic files.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L112) · [`Abc_CommandDebug`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1523)

Symbols in the handler · [`Abc_NtkAutoDebug`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1527) · [`Abc_NtkRetimeDebug`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1528)

[`help`](help.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
