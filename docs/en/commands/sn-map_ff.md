# `@map_ff`

[简体中文](../../zh/commands/sn-map_ff.md)

Match native flip-flop and latch bits to library cells. Use `-i` for a survey. The `-d` option discards explicit initialization and can change behavior.

![Flip-flops and latches → Match bit semantics → Bound library cells](../figures/sn-map_ff.svg)

## When to use

Before running the example · [`@read`](sn-read.md) → [`@read_lib`](sn-read_lib.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@read_lib cells.lib
@map_ff -i
```

## How it works

With `-i`, the `eligible cells` count describes available library choices. Actual binding checks controls and initialization bit by bit, so some registers may remain unsupported even with eligible cells.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@map_ff [-d | -i]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-d` | discard explicit register initialization for physical evaluation only | — |
| `-i` | survey selected sequential cells without mutation | — |
| `-h` | Show usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1134) · [`Sn_CommandMapFf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1821)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1834) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1835) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1890) · [`Sn_ManFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1897) · [`Sn_ManAdvanceRevision`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1900)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [`@read_lib`](sn-read_lib.md) · [Glossary](../glossary.md)
