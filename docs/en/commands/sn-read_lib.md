# `@read_lib`

[简体中文](../../zh/commands/sn-read_lib.md)

Load and validate an SN mapping target while preserving parser-order cell IDs. Binary targets also need the original text with matching size and hash.

![Target library → Validate source and IDs → SN mapping target](../figures/sn-read_lib.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@read_lib cells.lib
```

## How it works

Libraries loaded together must use consistent time and load units. Mixed nominal corners still allow functional and area mapping, but disable SCL timing and sizing.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@read_lib [-m] <file.lib|file.snlib> [file.lib|file.snlib ...]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-m` | enables two-output mapping cells with checked physical pin correspondence | — |
| `-h` | Show usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1140) · [`Sn_CommandReadLib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2643)

Symbols in the handler · [`Abc_SclProduceGenlibStrSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2645) · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2664) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2666) · [`Abc_SclReadLiberty`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2793) · [`Abc_SclLibFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2803)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
