# `&bmiter`

[简体中文](../../zh/commands/gia-bmiter.md)

Build a boundary miter for the current specification and an implementation. Check boundary port correspondence before running it.

![Spec and implementation → Pair boundary signals → Boundary miter](../figures/gia-bmiter.svg)

## When to use

Before running the example · [`&read`](gia-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read spec.aig
&bmiter -I 2 impl.aig
```

## How it works

This revision parses `-I` without passing its value to `Gia_ManBoundaryMiter`. The generated graph replaces the GIA and still requires solving.

A typical combinational miter compares paired outputs and ORs their differences. Any assignment activating that signal distinguishes the two designs.

## Options

```text
&bmiter -I <biNum> [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <biNum>` | number of boundary inputs | — |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check name and position matching. Implication rules out differences in only one direction. Equivalence requires both.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L133) · [`Abc_CommandAbc9BMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4191)

Symbols in the handler · [`Gia_ManBoundaryMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4193) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4238) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4245)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`&read`](gia-read.md) · [Glossary](../glossary.md)
