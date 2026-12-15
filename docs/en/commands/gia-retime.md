# `&retime`

[简体中文](../../zh/commands/gia-retime.md)

Retime registers forward through combinational logic under an iteration limit. The graph must already contain registers.

![Registers before logic → Move forward across logic → New stage boundaries](../figures/gia-retime.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&retime -N 2
&ps
```

Example output

```text
interlock : i/o =      1/      1  ff =      3  and =       3  lev =    2 (   1.00)  mem = 0.00 MB
```

## How it works

In this example the register count grows from two to three bits and the maximum depth from one to two levels. The `-N 2` bound controls iterations and cannot guarantee a shorter combinational path.

Retiming moves registers across logic to redistribute depth among stages. Feedback loops and initial-state constraints limit legal moves.

## Options

```text
&retime [-N <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of incremental iterations | 100 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Compare both register count and longest path. Use sequential verification when state encoding changes.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L131) · [`Abc_CommandAbc9Retime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3693)

Symbols in the handler · [`Gia_ManRetimeForward`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3734)

[`retime`](retime.md) · [`dsec`](dsec.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
