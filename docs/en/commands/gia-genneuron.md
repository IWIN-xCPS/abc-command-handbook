# `&genneuron`

[简体中文](../../zh/commands/gia-genneuron.md)

Generate a single neuron from hexadecimal weights and bias.

![Hex weights and bias → Encode weighted sum → Single neuron circuit](../figures/gia-genneuron.svg)

## When to use

Put one weight per line and the bias last.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&genneuron -I 4 -K 4 weights.txt
```

## How it works

For three weights and one bias, `-I 4` creates 12 input bits. The bias is a constant in the computation and takes no extra input pins.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&genneuron [-IK <num>] [-dvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the bit-width of each input | undefined |
| `-K num` | the LUT size for logic structuring | undefined |
| `-d` | toggles dumping RTL Verilog | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L84) · [`Abc_CommandAbc9GenNeuron`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L826)

Symbols in the handler · [`Gia_ManGenNeuron`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L828) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L882) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L882)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
