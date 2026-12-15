# `&miter2`

[简体中文](../../zh/commands/gia-miter2.md)

Build a miter between two copies of the design using an initialization file. Its string must cover primary inputs as well as registers.

![Initialization file → Set up two design copies → Compare with a miter](../figures/gia-miter2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/flows/bug.blif
strash
&get
&miter2 initial.txt
```

## How it works

The primary-input prefix must contain only `x` or `X`. Lowercase shares that input between copies, uppercase allocates an independent input to the second copy, and register positions also accept 0 or 1.

A typical combinational miter compares paired outputs and ORs their differences. Any assignment activating that signal distinguishes the two designs.

## Options

```text
&miter2 [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check name and position matching. Implication rules out differences in only one direction. Equivalence requires both.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L119) · [`Abc_CommandAbc9Miter2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2329)

Symbols in the handler · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2367) · [`Extra_FileReadContents`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2374) · [`Extra_StringClean`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2375) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2376) · [`Gia_ManMiter2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2383)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
