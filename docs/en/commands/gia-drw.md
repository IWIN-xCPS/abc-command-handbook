# `&drw`

[简体中文](../../zh/commands/gia-drw.md)

Use one cut per node for a fast rewrite. Check node savings with the default level constraint enabled.

![One cut per node → Try a local rewrite → Check node savings · The identity illustrates a candidate. In the recorded run 25 cut states were explored and zero rewrites were applied.](../figures/gia-drw.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&drw -v
&ps
```

Example output

```text
&drw: ANDs 20 -> 20. Rewrites = 0. Merges = 0. Cut states = 25. Limited = 0.
&drw: import 0.000000  cuts 0.000000  evaluate 0.000000  update 0.000000  export 0.000000  total 0.000000 sec
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

`Cut states = 25` counts states explored during cut search. `Rewrites = 0` shows that none resulted in an applied rewrite.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&drw [-lvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | toggle preserving the number of levels | yes |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L136) · [`Abc_CommandAbc9Drw`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3071)

Symbols in the handler · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3091) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3091) · [`Drw_ManRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3096)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
