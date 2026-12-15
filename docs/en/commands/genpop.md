# `genpop`

[简体中文](../../zh/commands/genpop.md)

Construct a cascade of population-count LUTs to study how stages encode the number of asserted inputs.

![Ten input bits → Count the five ones → Encode the count in binary · The value can range from 0 to 10. Four output bits suffice for all eleven results, even though this pattern gives only 5.](../figures/genpop.svg)

## When to use

See how a population counter combines partial counts to count the input bits set to one.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
genpop -N 10 -K 6 pop.v
```

## How it works

Ten inputs have eleven possible population counts from 0 to 10, requiring at least four binary bits. The option `-K 6` sets each LUT’s input width.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
genpop [-NK num] [-vh] <file.v>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the number of support variables | 10 |
| `-K <num>` | the number of LUT inputs | 6 |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L75) · [`Abc_CommandGenPop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L818)

Symbols in the handler · [`Abc_NtkLutCascadeFromPopcountLuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L820)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
