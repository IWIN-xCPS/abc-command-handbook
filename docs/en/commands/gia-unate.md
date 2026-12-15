# `&unate`

[简体中文](../../zh/commands/gia-unate.md)

Inspect unateness of combinational outputs. Positive unateness means raising an input cannot lower the output.

![Raise one input from 0 to 1 → Hold all other inputs fixed → Can the output fall? · Hold y fixed and raise x. The AND never falls for either value of y, so it is positive unate in x.](../figures/gia-unate.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&unate
```

Example output

```text
Ins/Outs =    2/   1.  Total supp =     2.  Total unate =     2.
Total time =     0.00 sec
```

## How it works

Both `Total supp` and `Total unate` equal two for AND. Raising either input preserves or raises the output.

Fanin traversal finds structural support. A variable affects the function only if its two cofactors differ on some assignment.

## Options

```text
&unate [-avh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggle using efficient computation for all pairs | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Restructuring can change the reachable nodes. Check input order before interpreting support indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L132) · [`Abc_CommandAbc9Unate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2904)

Symbols in the handler · [`Gia_ManCheckUnateTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2906)

[`print_supp`](print_supp.md) · [`print_io`](print_io.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
