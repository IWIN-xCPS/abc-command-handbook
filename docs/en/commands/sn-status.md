# `@status`

[简体中文](../../zh/commands/sn-status.md)

Compare the SN revision, saved extraction boundary and current GIA to check eligibility for `@put` or `@put -n`.

![SN revision + GIA → Check saved boundary → Eligibility for @put](../figures/sn-status.svg)

## When to use

Before running the example · [`@read`](sn-read.md) → [`@blast`](sn-blast.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@blast -c
@status
```

## How it works

Even matching port counts can yield `interface reordered or renamed`. The check compares interface signatures and reports insertion eligibility separately for the GIA and the ordinary mapped network.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@status [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1145) · [`Sn_CommandStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3916)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3927) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3929) · [`Sn_ManHasUserHierarchy`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3937) · [`Sn_BlastModeName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3944) · [`Gia_ManAndNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3955)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
