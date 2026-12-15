# `&gen_hie`

[简体中文](../../zh/commands/gia-gen_hie.md)

Connect up to 16 AIGER modules in hierarchical Verilog. Each stage must supply enough outputs for the next stage’s inputs.

![AIGER modules → Connect stages by port → Hierarchical Verilog](../figures/gia-gen_hie.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&write orig.aig
&gen_hie -F block.v orig.aig
```

Output files · `block.v` · `orig.aig` · `orig.v`

Example output

```text
Dumped Verilog file "orig.v"
Dumped hierarchical design into file "block.v"
```

## How it works

Even a single input module produces two files here. Keep both `orig.v`, which implements the module, and `block.v`, which instantiates it at the top level.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&gen_hie [-F <file>] [-vh] <file[1]> <file[2]> ... <file[N]>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F <file>` | the output file name (optional) | "sandwich.v" |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L89) · [`Abc_CommandAbc9GenHie`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2151)

Symbols in the handler · [`Gia_GenSandwich`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2153)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [Glossary](../glossary.md)
