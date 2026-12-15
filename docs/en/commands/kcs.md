# `kcs`

[简体中文](../../zh/commands/kcs.md)

Apply k-Liveness to check repeated visits under increasing bounds. Inspect the proof status at each k.

![Set visit bound k → Check repeated visits → Raise k if needed](../figures/kcs.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read liveness.aig
kcs
```

## How it works

With `-c` the command looks for constraint outputs prefixed by `csSafetyInvar_`. Renaming ports can affect detection.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
kcs [-cmgCh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | verification with constraints, looks for POs prefixed with csSafetyInvar_ | — |
| `-m` | discovers monotone signals | — |
| `-C` | verification with discovered monotone signals | — |
| `-g` | verification with user-supplied barriers, looks for POs prefixed with csLevel1Stabil_ | — |
| `-h` | print usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L115) · [`Abc_CommandCS_kLiveness`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L525)

Symbols in the handler · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L592) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L593) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/kliveness.c#L659)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [Glossary](../glossary.md)
