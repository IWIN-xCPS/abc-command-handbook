# `&iwls21test`

[简体中文](../../zh/commands/gia-iwls21test.md)

Evaluate a classifier on IWLS 2021 contest data.

![IWLS 2021 samples → Simulate classifier → Compare predicted labels](../figures/gia-iwls21test.svg)

## When to use

Supply a combinational design with ten outputs, optionally passing the AIGER file alongside the data.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&iwls21test classifier.aig samples.bin
```

## How it works

With one file the command evaluates the dataset on the current GIA. With two files it loads a temporary circuit from the first file and frees it after evaluation.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&iwls21test [-vh] [-D file] <file1> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-D file` | file name to dump statistics | none |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L109) · [`Abc_CommandAbc9Iwls21Test`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1996)

Symbols in the handler · [`Gia_ManTestWordFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1998) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2030) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2041)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
