# `&acec2`

[简体中文](../../zh/commands/gia-acec2.md)

Compare combinational circuits using checked arithmetic regions. Verify bit order because ports match by index.

![Bit-aligned circuits → Check arithmetic regions → Compare remaining logic](../figures/gia-acec2.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md)

## Quick start

```abc
read examples/lab/adder8.blif
strash
&get
&write adder.aig
&acec2 adder.aig
```

Output files · `adder.aig`

Example output

```text
Networks are equivalent.  Time = 0.000 sec.
```

## How it works

The single-file example takes the first side from the current graph. Mode `-m` needs a register-free miter with an even number of outputs.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
&acec2 [-CTKW <num>] [-anspmvh] [file1] <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C <num>` | initial SAT conflicts per query, 0 = unlimited | 1000 |
| `-T <num>` | shared runtime limit in seconds, 0 = unlimited | 0 |
| `-K <num>` | retained cuts per node, 1..64 | 16 |
| `-W <num>` | arithmetic width limit, 1..65536 | 4096 |
| `-a` | toggle exact polynomial reasoning | yes |
| `-n` | toggle all arithmetic reasoning | yes |
| `-s` | toggle the established CEC sweeping engine | yes |
| `-p` | toggle selecting newly shared normalized roots | yes |
| `-m` | toggle checking the current dual-output miter | no |
| `-v` | toggle detailed statistics | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L132) · [`Abc_CommandAbc9Acec2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4631)

Symbols in the handler · [`Acec2_SetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4640) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4669) · [`Acec2_SolveMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4674) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4693) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4696)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [Glossary](../glossary.md)
