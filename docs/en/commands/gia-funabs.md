# `&funabs`

[简体中文](../../zh/commands/gia-funabs.md)

Abstract a single-output combinational function by cofactor classes of selected inputs. Leave at least one input unabstracted.

![Selected inputs → Classify cofactors → Abstract each class · The first two variables give four assignments but only two distinct residual functions.](../figures/gia-funabs.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&cone`](gia-cone.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&cone -O 0
&funabs -v 0 1
&ps
```

Example output

```text
Abstracting variables: Vector has 2 entries: { 0 1 }
2 -> 2: 0001
Generated AIG with 3 inputs and 8 nodes representing 2 PIs with 2 columns.
pilot    : i/o =      3/      1  and =       8  lev =    4 (   4.00)  mem = 0.00 MB
```

## How it works

Fixing the first two inputs of an eight-way AND leaves constant 0 for `00`, `01` and `10`. Only `11` leaves the AND of the other six inputs, so four assignments form two classes.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&funabs [-KR num] [-epvh] <node1> <node2> ... <nodeN>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the number of primary inputs | 6 |
| `-R num` | the number of random K-set to try | 0 |
| `-e` | toggles enumerating bound sets of the given size | no |
| `-p` | toggles printing statistics only | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L171) · [`Abc_CommandAbc9FunAbs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5237)

Symbols in the handler · [`Gia_ManDupEncode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5239) · [`Gia_ManCofClassPattern`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5240) · [`Gia_ManCofClassRand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5241) · [`Gia_ManCofClassEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5242)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&cone`](gia-cone.md) · [Glossary](../glossary.md)
