# `&symfun`

[简体中文](../../zh/commands/gia-symfun.md)

Construct symmetric functions based on input population count.

![Permute three bits → Both have two ones → Majority returns 1 · A three-input majority depends only on the number of high bits. Moving either 1 does not change the result.](../figures/gia-symfun.svg)

## When to use

A three-input majority asserts when at least two bits are high.

## Quick start

```abc
&symfun -M 3
&ps
```

Example output

```text
sym      : i/o =      3/      1  and =       6  lev =    4 (   4.00)  mem = 0.00 MB
```

## How it works

Three inputs allow four Hamming weights. Majority is true only at weights two and three.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&symfun [-MHXW num] [-vh] <str0> <str1> ... <str(N-1)>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M <num>` | generate the majority gate with the given input count | unused |
| `-H <num>` | generate the 1-hot condition with the given input count | unused |
| `-X <num>` | generate the xor-gate with the given input count | unused |
| `-W <num>` | generate the weight(W) function with the given input count | unused |
| `-v` | toggles verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L84) · [`Abc_CommandAbc9SymFun`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1639)

Symbols in the handler · [`Gia_ManGenSymFun`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1641) · [`Abc_Tt6Mask`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1693) · [`Abc_Base2Log`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1706) · [`Abc_TtReadBin64`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1725)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
