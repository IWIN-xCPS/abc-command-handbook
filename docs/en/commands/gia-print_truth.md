# `&print_truth`

[简体中文](../../zh/commands/gia-print_truth.md)

Display output truth tables in hexadecimal to check small functions by hand. The entire graph must have at most six combinational inputs.

![Up to 6 inputs → Evaluate output functions → Hex truth tables · Input 11 sets bit 3. Writing the highest bit first gives 1000₂, or hexadecimal 8.](../figures/gia-print_truth.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&print_truth
```

Example output

```text
Output        0 : 0x8
```

## How it works

The four bits of `0x8` are `1000`. Reading from the least significant bit gives the results for input indices 0, 1, 2 and 3, so only two simultaneous ones produce a one.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
&print_truth [-OR num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-O num` | the index of first PO to print | 0 |
| `-R num` | (optional) the number of outputs to extract | all |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L131) · [`Abc_CommandAbc9PrintTruth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2817)

Symbols in the handler · [`Gia_LutComputeTruth6Simple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2819) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2873) · [`Extra_PrintHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2878) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2878)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
