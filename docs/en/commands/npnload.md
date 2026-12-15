# `npnload`

[简体中文](../../zh/commands/npnload.md)

Load a saved six-input function library for reuse in permutation and polarity classification.

![Saved NPN library → Read six-input functions → Reusable NPN classes](../figures/npnload.svg)

## When to use

Reuse a function library organized by input order and polarity in a new session.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
npnload functions.npn
```

## How it works

A six-input function has 64 input patterns. NPN equivalence permits input negation, permutation and output negation, allowing reuse across a class.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
npnload <filename>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L147) · [`Abc_CommandNpnLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3409)

Symbols in the handler · [`Npn_ManLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3411)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [Glossary](../glossary.md)
