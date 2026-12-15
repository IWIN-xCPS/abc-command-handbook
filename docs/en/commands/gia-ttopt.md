# `&ttopt`

[简体中文](../../zh/commands/gia-ttopt.md)

Optimize truth tables with bounded supports and grouped outputs. Inspect how care conditions affect the available changes.

![Grouped output functions → Restrict to valid inputs → Optimize small truth tables](../figures/gia-ttopt.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
&ttopt care.aig
```

## How it works

Output groups can share a local input set. Table size rises exponentially with the group’s support union.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
&ttopt [-IORX num] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the input support size | 6 |
| `-O num` | the output group size | 2 |
| `-R num` | patterns are cares starting this value | 0 |
| `-X num` | the number of optimization rounds | 20 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | prints the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L141) · [`Abc_CommandAbc9Ttopt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3281)

Symbols in the handler · [`Abc_CommandAbc9BCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3349) · [`Gia_ManTtoptCare`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3356) · [`Gia_ManTtopt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3358)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
