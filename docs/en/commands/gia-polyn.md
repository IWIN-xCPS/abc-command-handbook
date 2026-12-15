# `&polyn`

[简体中文](../../zh/commands/gia-polyn.md)

Expand the AIG into an algebraic polynomial to inspect arithmetic terms and signs. Signed interpretation is optional.

![AIG and sign convention → Expand algebraically → Polynomial terms](../figures/gia-polyn.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&polyn
```

Example output

```text
HashC = 2. HashM = 3.  Total = 2. Left = 1.  Used = 1.  Time =     0.00 sec
```

## How it works

The `-S` signature encodes coefficients as powers of two. For instance, `2*o0` weights the first output by four and `-0*o0` weights it by minus one.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
&polyn [-N num] [-oasvwh] [-S str]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of additional primary outputs (-1 = unused) | 0 |
| `-S str` | (optional) the output signature as a character string | — |
| `-o` | toggles old computation | no |
| `-a` | toggles simple computation | yes |
| `-s` | toggles signed computation | no |
| `-v` | toggles printing verbose information | no |
| `-w` | toggles printing very verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L78) · [`Abc_CommandAbc9Polyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L401)

Symbols in the handler · [`Gia_PolynBuild2Test`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L403) · [`Abc_CommandAbc9Esop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L454) · [`Gia_PolynReorder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L464) · [`Gia_PolynBuild`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L465)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
