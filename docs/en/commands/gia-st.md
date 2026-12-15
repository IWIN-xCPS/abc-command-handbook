# `&st`

[简体中文](../../zh/commands/gia-st.md)

Rehash the GIA to share nodes with identical inputs and polarities. Select how to handle explicit multiplexers.

![Matching fanin signals → Hash including polarities → One shared AND node · Ordering fanins makes ab and ba share a key. The complemented edge in a ∧ ¬b requires a different key.](../figures/gia-st.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&st
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

Structural hashing keys on fanins and polarity. Matching keys share a node. The rebuilt example retains 20 ANDs.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&st [-LM num] [-bacmrusih]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-L num` | create MUX when sum of refs does not exceed this limit | 2 |
| `-M num` | create an AIG with additional primary inputs | 0 |
| `-b` | toggle adding buffers at the inputs and outputs | no |
| `-a` | toggle additional hashing | no |
| `-c` | toggle collapsing hierarchical AIG | no |
| `-m` | toggle converting to larger gates | no |
| `-r` | toggle rehashing AIG while preserving mapping | no |
| `-u` | toggle unhashing AIG while preserving mapping | no |
| `-s` | toggle using MUX restructuring | no |
| `-i` | toggle complementing the POs of the AIG | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L155) · [`Abc_CommandAbc9Strash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3549)

Symbols in the handler · [`Gia_ManDupMuxRestructure`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3551) · [`Gia_ManDupUnhashMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3552) · [`Gia_ManForEachPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3629) · [`Gia_ObjFlipFaninC0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3630) · [`Gia_ManDupAddBufs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3635)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
