# `&demiter`

[简体中文](../../zh/commands/gia-demiter.md)

Separate mismatch terms in a single-output miter by looking for a top-level OR. Success depends on the structure still present.

![Single miter output → Split top-level OR → Separate mismatch terms · A visible OR at the root lets ABC expose the terms separately. A 1 on either term raises the original output.](../figures/gia-demiter.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`balance`](balance.md) → [`miter`](miter.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
balance
miter examples/pilot.blif
&get
&demiter
&ps
```

Example output

```text
The miter is OR-decomposable into 4 parts.
pilot_pilot_miter : i/o =     10/      4  and =      29  lev =    8 (   7.00)  mem = 0.00 MB
```

## How it works

`OR-decomposable into 4 parts` accounts for the four resulting outputs. A 1 on any one of them is sufficient to assert the original comparison output.

A typical combinational miter compares paired outputs and ORs their differences. Any assignment activating that signal distinguishes the two designs.

## Options

```text
&demiter [-ftdvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-f` | write files with two sides of a dual-output miter | no |
| `-t` | write files with two sides of a two-word miter | no |
| `-d` | take single-output and decompose into dual-output | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check name and position matching. Implication rules out differences in only one direction. Equivalence requires both.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L130) · [`Abc_CommandAbc9Demiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3871)

Symbols in the handler · [`Gia_ManDemiterTwoWords`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3914) · [`Gia_ManDemiterDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3916) · [`Extra_FileNameGeneric`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3919) · [`Gia_AigerWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3924) · [`Gia_ManDemiterToDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3940)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`balance`](balance.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
