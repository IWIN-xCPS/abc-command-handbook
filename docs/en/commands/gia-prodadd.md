# `&prodadd`

[简体中文](../../zh/commands/gia-prodadd.md)

Generate separate AIGER files for partial products and the adder tree at the chosen operand widths, so each multiplication stage can be studied independently.

![Operand widths → Split multiplication → Partial products and tree](../figures/gia-prodadd.svg)

## When to use

Study partial product generation and summation separately in a multiplier.

## Quick start

```abc
&prodadd -A 4 -B 4
```

Output files · `prod44.aig` · `tree44.aig`

Example output

```text
Dumped files "prod44.aig" and "tree44.aig".
```

## How it works

Two unsigned four-bit operands produce 16 partial products. Bits i and j contribute weight 2 raised to (i + j), so the adder tree combines terms by weight into an eight-bit result.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&prodadd [-ABSscvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A num` | the bit-width of the first arg | 4 |
| `-B num` | the bit-width of the second arg | 4 |
| `-S num` | random seed used the node ordering | 0 |
| `-s` | toggle using signed operation | no |
| `-c` | toggle using CLA in the adder tree | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L81) · [`Abc_CommandAbc9ProdAdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L608)

Symbols in the handler · [`Gia_ManProdAdderGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L669)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
