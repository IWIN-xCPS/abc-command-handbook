# `&drwsat`

[简体中文](../../zh/commands/gia-drwsat.md)

Run a quick rewrite, refactor and rewrite sequence on a plain AIG before verification. Invoke a solver separately.

![First rewrite → Refactor local logic → Rewrite again before SAT](../figures/gia-drwsat.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&drwsat -v
&ps
```

Example output

```text
&drw: ANDs 20 -> 20. Rewrites = 0. Merges = 0. Cut states = 25. Limited = 0.
&drw: import 0.000000  cuts 0.000000  evaluate 0.000000  update 0.000000  export 0.000000  total 0.000000 sec
&drf: ANDs 20 -> 20. Rewrites = 0. Merges = 0. Cuts = 8. Limited = 0.
…
&drw: import 0.000000  cuts 0.000000  evaluate 0.000000  update 0.000000  export 0.000000  total 0.000000 sec
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

With `-v`, read the AND count in each of the three passes. All three report `20 -> 20` here, so this preprocessing leaves the circuit the same size.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&drwsat [-bvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-b` | toggle internal balancing | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L137) · [`Abc_CommandAbc9Drwsat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2968)

Symbols in the handler · [`Drw_ManRwsat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2988)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
