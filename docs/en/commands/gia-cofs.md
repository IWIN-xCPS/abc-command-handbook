# `&cofs`

[简体中文](../../zh/commands/gia-cofs.md)

Generate cofactors over selected variables. With the decomposition order known, `-u` recombines them using multiplexers.

![Selected variables → Enumerate assignments → Family of cofactors · Each output contributes two cofactors for one selected variable. Three outputs therefore become six.](../figures/gia-cofs.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&cofs -N 1
&ps
```

Example output

```text
Warning: Cofactoring the first 1 inputs.
pilot    : i/o =     10/      6  and =      24  lev =    6 (   3.50)  mem = 0.00 MB
```

## How it works

Setting one variable to 0 and 1 produces two subfunctions per output. The three original outputs become six.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&cofs [-VN num] [-luvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-V num` | the zero-based ID of one variable to cofactor | 0 |
| `-N num` | cofactoring the given number of first input variables | 0 |
| `-l` | toggle cofactoring last variables instead | no |
| `-u` | undo cofactoring (recombine cofactors using muxes) | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L158) · [`Abc_CommandAbc9Cofs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3931)

Symbols in the handler · [`Gia_ManDupCofs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3933) · [`Gia_ManDupUnCofs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3934) · [`Abc_CommandAbc9Cof`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3981) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3994)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
