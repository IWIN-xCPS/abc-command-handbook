# `&append`

[简体中文](../../zh/commands/gia-append.md)

Append another AIGER design with separate inputs and outputs by default. Check port correspondence before sharing inputs.

![GIA and AIGER file → Keep inputs separate → Combine output lists · Each AND has its own inputs. Both outputs remain available separately. A miter would compare them.](../figures/gia-append.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&write orig.aig
&append orig.aig
&ps
```

Output files · `orig.aig`

Example output

```text
and2     : i/o =      4/      2  and =       2  lev =    1 (   1.00)  mem = 0.01 MB
```

## How it works

Appending two separate two-input ANDs gives four inputs and two outputs. No XOR has been added to flag mismatches.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&append [-ivh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-i` | toggle sharing combinational inputs | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Read the file in a fresh session and check ports, registers and order. Rebuilding the graph can invalidate old indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L162) · [`Abc_CommandAbc9Append`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4266)

Symbols in the handler · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4310) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4316) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4322) · [`Gia_ManDupAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4328)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
