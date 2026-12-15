# `&psig`

[简体中文](../../zh/commands/gia-psig.md)

Inspect sequential control structure by recognizing enable, set and reset signals around registers.

![Register input logic → Recognize control patterns → Enable, set and reset](../figures/gia-psig.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&psig
```

Example output

```text
Flops with set/reset =      2. Flops with enable =      0.
Set signals (total = 0  driven = 0)
Reset signals (total = 1  driven = 2)
Enable signals (total = 0  driven = 0)
```

## How it works

`Reset signals (total = 1 driven = 2)` identifies one reset signal shared by two registers. The first number counts distinct controls and the second counts affected state bits.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
&psig [-rh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-r` | toggle printing set/reset signals | yes |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L128) · [`Abc_CommandAbc9PSig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2641)

Symbols in the handler · [`Abc_CommandAbc9PSigs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2661) · [`Gia_ManDetectSeqSignals`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2669)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
