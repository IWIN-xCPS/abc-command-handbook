# `&str_eco`

[简体中文](../../zh/commands/gia-str_eco.md)

Apply an ECO patch to the current implementation by SAT sweeping, then check the patched design with a miter. This entry checks for one positional argument.

![Current implementation → Patch via SAT sweeping → Verify with a miter](../figures/gia-str_eco.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
&str_eco patch.aig
```

## How it works

The current graph supplies the implementation and the positional argument supplies the patch. The synopsis shows two files despite the one-file check.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&str_eco [-vsh] <patch.aig>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles printing verbose information | no |
| `-s` | toggles skipping structural hash | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L135) · [`Abc_CommandAbc9StrEco`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4515)

Symbols in the handler · [`Cec4_ManSimulateTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4517) · [`Cec4_ManSetParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4518) · [`Cec_ManCecSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4529) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4569) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4575)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
