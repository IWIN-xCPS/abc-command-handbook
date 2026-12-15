# `&mltest`

[简体中文](../../zh/commands/gia-mltest.md)

Compare sample labels with the first output of a combinational GIA. The report includes errors, accuracy and a simple guessing baseline.

![Labeled samples → Compare first output → Errors and accuracy](../figures/gia-mltest.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/lab/and2.blif
strash
&get
&mltest -D report.txt test.pla
```

## How it works

Use a multiple of 64 data rows, each containing the input bits followed by one label bit. For a two-input AND, a row such as `11 1` ends with the expected output of one.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&mltest [-vh] [-D file] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-D file` | file name to dump statistics | none |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L108) · [`Abc_CommandAbc9MLTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1924)

Symbols in the handler · [`Gia_ManTestOneFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1926)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
