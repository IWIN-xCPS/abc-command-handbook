# `&dsdinfo`

[简体中文](../../zh/commands/gia-dsdinfo.md)

Inspect disjoint-support relationships for one input. The matrix path requires a single-output graph, so extract the target cone first.

![Single-output cone → Select one input → Inspect support relations](../figures/gia-dsdinfo.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&cone`](gia-cone.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&cone -O 0
&dsdinfo -V 0
```

Example output

```text
     :    0   1   2   3   4   5   6   7
   0 :
   1 :            .   .   .   .   .   .
…
   6 :                                .
   7 :
```

## How it works

With `-V 0` the upper triangle pairs the remaining variables around input 0. A `.` means the corresponding check output simplified to constant 0 and a `+` means it did not.

Disjoint-support decomposition seeks subfunctions over non-overlapping input sets. A component that cannot be decomposed further may remain intact.

## Options

```text
&dsdinfo [-V num] [-drvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-V num` | the zero-based index of the input variable | -1 |
| `-d` | toggles showing DSD structure | no |
| `-a` | Source · Toggle processing all entries | — |
| `-r` | toggles recursive cofactoring to get a full DSD | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check support and variable order. Different structures can implement the same function.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L172) · [`Abc_CommandAbc9DsdInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5355)

Symbols in the handler · [`Gia_ManPrintDsdMatrix`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5357) · [`Gia_ManCheckDsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5358) · [`Gia_ManRecurDsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5359) · [`Gia_ManDupCofactorVar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5413)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`read`](read.md) · [`&get`](gia-get.md) · [`&cone`](gia-cone.md) · [Glossary](../glossary.md)
