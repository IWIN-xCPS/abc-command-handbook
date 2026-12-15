# `@map_srl`

[简体中文](../../zh/commands/sn-map_srl.md)

Recognize shift-register memories and extract behavioral SRL primitives that preserve the shifting operation.

![Memory updates → Identify shift behavior → SRL primitives](../figures/sn-map_srl.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@map_srl -v
```

## How it works

A typical candidate loads external data only at entry zero. Other entries receive the preceding value on a shared clock and enable, a pattern generally absent from randomly addressed writes.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@map_srl [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | print mapping statistics | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1135) · [`Sn_CommandMapSrl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1982)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1995) · [`Sn_CommandMapTech`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1997)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
