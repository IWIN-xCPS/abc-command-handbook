# `&unpipe`

[简体中文](../../zh/commands/gia-unpipe.md)

Try removing pipeline flops to obtain a combinational graph. Verify the pipeline assumptions before using it in a comparison.

![Pipeline stages → Try removing stage registers → Inspect combinational logic](../figures/gia-unpipe.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&unpipe
&ps
```

Example output

```text
pipeline : i/o =      1/      1  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## How it works

Register boundaries determine the cycle alignment. Account for the corresponding shift after removal. After removing the shift pipeline, `&ps` shows `and = 0` and `lev = 0`. The input passes straight to the output.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
&unpipe [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L145) · [`Abc_CommandAbc9Unpipeline`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L5007)

Symbols in the handler · [`Gia_ManDupUnpipeline`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L5009)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
