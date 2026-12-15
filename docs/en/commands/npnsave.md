# `npnsave`

[简体中文](../../zh/commands/npnsave.md)

Write the current six-input function library to a file for later sessions to read with `npnload`.

![Six-input functions → Save current NPN library → File for npnload](../figures/npnsave.svg)

## When to use

Save the function library before ending a session so you can load it next time.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
npnsave functions.npn
```

## How it works

The handler passes the filename to `Npn_ManSave`. Export a separate netlist if you need the current circuit and its interface.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
npnsave <filename>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L148) · [`Abc_CommandNpnSave`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3449)

Symbols in the handler · [`Npn_ManSave`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3451)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [Glossary](../glossary.md)
